
import csv
from pathlib import Path
from collections import Counter
from itertools import groupby
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parent


def read_csv(filename, expected_columns, expected_rows):
    with (ROOT / filename).open(
        encoding="utf-8", newline=""
    ) as file:

        reader = csv.DictReader(file)

        assert reader.fieldnames == expected_columns, (
            f"{filename}: incorrect column names"
        )

        rows = list(reader)

        assert len(rows) == expected_rows, (
            f"{filename}: expected {expected_rows} rows, "
            f"found {len(rows)}"
        )

    print(f"PASS: {filename} columns and row count")
    return rows


# 1. Cluster-band cells
cells = read_csv(
    "cluster_band_cells.csv",
    [
        "city",
        "cluster",
        "band",
        "cell_label",
        "delivered_orders",
        "within_sla_orders",
        "compliance_pct",
        "avg_minutes",
        "rank_overall",
    ],
    24
)

expected_worst = [
    ("Whitefield - Lunch", 42.63),
    ("Andheri - Evening", 48.49),
    ("Koramangala - Evening", 59.54),
]

actual_worst = [
    (row["cell_label"], float(row["compliance_pct"]))
    for row in cells[:3]
]

assert actual_worst == expected_worst

assert [int(row["rank_overall"]) for row in cells[:3]] == [
    1, 2, 3
]

ranks = [int(row["rank_overall"]) for row in cells]
assert ranks == sorted(ranks)

assert cells[-1]["cell_label"] == "Thane - Morning"
assert float(cells[-1]["compliance_pct"]) == 93.40

assert sum(
    int(row["delivered_orders"]) for row in cells
) == 5616

assert all(
    int(row["delivered_orders"]) >= 150
    for row in cells
)

assert sum(
    float(row["compliance_pct"]) < 60
    for row in cells
) == 3

assert sum(
    float(row["compliance_pct"]) < 80
    for row in cells
) == 8

assert len({
    (row["cluster"], row["band"]) for row in cells
}) == 24

print("PASS: cell rankings, best cell and thresholds")


# 2. Daily compliance
daily = read_csv(
    "daily_compliance.csv",
    [
        "order_date",
        "delivered_orders",
        "compliance_pct",
    ],
    28
)

expected_dates = [
    (date(2026, 10, 5) + timedelta(days=i)).isoformat()
    for i in range(28)
]

assert [row["order_date"] for row in daily] == expected_dates

assert float(daily[0]["compliance_pct"]) == 76.50
assert float(daily[-1]["compliance_pct"]) == 73.91

lowest_day = min(
    daily,
    key=lambda row: float(row["compliance_pct"])
)

assert lowest_day["order_date"] == "2026-10-31"
assert float(lowest_day["compliance_pct"]) == 72.86

assert sum(
    int(row["delivered_orders"]) for row in daily
) == 5616

print("PASS: daily dates and compliance checkpoints")


# 3. Category compliance
categories = read_csv(
    "category_compliance.csv",
    [
        "category",
        "delivered_orders",
        "compliance_pct",
    ],
    5
)

assert categories[0]["category"] == "Fruits & Vegetables"

assert [
    float(row["compliance_pct"])
    for row in categories
] == [62.40, 81.63, 83.56, 84.57, 84.74]

assert sum(
    int(row["delivered_orders"]) for row in categories
) == 5616

assert {row["category"] for row in categories} == {
    "Dairy & Bread",
    "Fruits & Vegetables",
    "Snacks & Beverages",
    "Personal Care",
    "Household",
}

print("PASS: all five category results")


# 4. KPI summary
kpi = read_csv(
    "kpi_summary.csv",
    [
        "overall_compliance_pct",
        "first_7_days_pct",
        "last_7_days_pct",
    ],
    1
)

assert float(kpi[0]["overall_compliance_pct"]) == 79.01
assert float(kpi[0]["first_7_days_pct"]) == 80.97
assert float(kpi[0]["last_7_days_pct"]) == 76.14

print("PASS: KPI summary values")


# 5. Focus delivery minutes
focus = read_csv(
    "focus_delivery_minutes.csv",
    [
        "order_id",
        "city",
        "cluster",
        "band",
        "delivery_minutes",
    ],
    780
)

counts = Counter(
    (row["cluster"], row["band"])
    for row in focus
)

assert counts == {
    ("Andheri", "Evening"): 332,
    ("Thane", "Morning"): 197,
    ("Whitefield", "Lunch"): 251,
}

actual_order = [
    (
        row["cluster"],
        row["band"],
        int(row["order_id"])
    )
    for row in focus
]

assert actual_order == sorted(actual_order)

assert len({
    row["order_id"] for row in focus
}) == 780

print("PASS: focus cell counts and sorting")


# 6. Reconcile focus probabilities with SQL cells
cell_lookup = {
    row["cell_label"]: row
    for row in cells
}

for key, group in groupby(
    focus,
    key=lambda row: (row["cluster"], row["band"])
):
    group_rows = list(group)

    minutes = [
        int(row["delivery_minutes"])
        for row in group_rows
    ]

    label = key[0] + " - " + key[1]

    n = len(minutes)
    within = sum(value <= 10 for value in minutes)
    compliance = round(within * 100 / n, 2)

    sql_row = cell_lookup[label]

    assert n == int(sql_row["delivered_orders"])
    assert within == int(sql_row["within_sla_orders"])
    assert compliance == float(sql_row["compliance_pct"])

    print(f"PASS: {label} reconciles at {compliance:.2f}%")


print("\nSUCCESS: All CSV validation checks passed.")
