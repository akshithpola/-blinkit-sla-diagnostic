
import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "blinkit_sla.db"


def read_queries(filename):
    """Read individual SQL statements from a SQL file."""
    queries = []
    buffer = ""

    for line in (ROOT / filename).read_text(
        encoding="utf-8"
    ).splitlines():

        if line.strip().startswith("--"):
            continue

        buffer += line + "\n"

        if sqlite3.complete_statement(buffer):
            queries.append(buffer.strip().rstrip(";"))
            buffer = ""

    return queries


def export_csv(conn, filename, query):
    """Export a query result with its original column names."""
    cursor = conn.execute(query)
    headers = [col[0] for col in cursor.description]
    rows = cursor.fetchall()

    with (ROOT / filename).open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerows(rows)

    print(f"{filename}: {len(rows)} data rows")


# Read the original SQL statements.
segments_query = read_queries("03_segments.sql")[0]
aggregation_queries = read_queries("02_aggregation_joins.sql")
trend_queries = read_queries("04_trend.sql")

# Task B3(a1), B3(d), and B5(a-b).
overall_query = aggregation_queries[0]
category_query = aggregation_queries[5]
daily_query = trend_queries[0]
first_week_query = trend_queries[1]
last_week_query = trend_queries[2]

# Remove only the HAVING condition for the category export.
category_export_query = category_query.replace(
    "HAVING COUNT(delivery_minutes) > 1000",
    ""
)

# Export 1: All 24 cluster-band cells.
# rank_in_city is deliberately omitted from the CSV.
cells_export_query = f"""
SELECT
    city,
    cluster,
    band,
    cell_label,
    delivered_orders,
    within_sla_orders,
    compliance_pct,
    avg_minutes,
    rank_overall
FROM (
    {segments_query}
)
ORDER BY rank_overall, cell_label
"""

# Export 4: Overall and weekly KPI summary.
kpi_export_query = f"""
SELECT
    (SELECT overall_compliance_pct
     FROM ({overall_query})) AS overall_compliance_pct,

    (SELECT compliance_pct
     FROM ({first_week_query})) AS first_7_days_pct,

    (SELECT compliance_pct
     FROM ({last_week_query})) AS last_7_days_pct
"""

# Export 5: Worst cell in each city and best overall cell.
focus_export_query = f"""
WITH ranked_cells AS (
    {segments_query}
),
focus_cells AS (
    SELECT city, cluster, band
    FROM ranked_cells
    WHERE rank_in_city = 1
       OR rank_overall = (
           SELECT MAX(rank_overall)
           FROM ranked_cells
       )
)

SELECT
    o.order_id,
    d.city,
    d.cluster,
    h.band,
    o.delivery_minutes

FROM orders AS o

INNER JOIN dark_stores AS d
    ON o.store_id = d.store_id

INNER JOIN hour_bands AS h
    ON STRFTIME('%H', o.order_ts) = h.hour_text

INNER JOIN focus_cells AS f
    ON d.city = f.city
   AND d.cluster = f.cluster
   AND h.band = f.band

WHERE o.status = 'Delivered'

ORDER BY d.cluster, h.band, o.order_id
"""

# Refuse to overwrite existing exports accidentally.
export_names = [
    "cluster_band_cells.csv",
    "daily_compliance.csv",
    "category_compliance.csv",
    "kpi_summary.csv",
    "focus_delivery_minutes.csv",
]

existing = [
    name for name in export_names
    if (ROOT / name).exists()
]

if existing:
    raise SystemExit(
        "Export stopped: existing CSV files found: "
        + ", ".join(existing)
    )

# Open the original database in read-only mode.
with sqlite3.connect(
    DB.as_uri() + "?mode=ro", uri=True
) as conn:

    export_csv(
        conn,
        "cluster_band_cells.csv",
        cells_export_query
    )

    export_csv(
        conn,
        "daily_compliance.csv",
        daily_query
    )

    export_csv(
        conn,
        "category_compliance.csv",
        category_export_query
    )

    export_csv(
        conn,
        "kpi_summary.csv",
        kpi_export_query
    )

    export_csv(
        conn,
        "focus_delivery_minutes.csv",
        focus_export_query
    )

print("\nAll five CSV exports completed.")
