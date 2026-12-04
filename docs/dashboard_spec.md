# Blinkit Delivery SLA Diagnostic — Dashboard Specification

## 1. Dashboard Overview

- Tool: Tableau Public
- Audience: Regional Operations Director
- Cities: Mumbai and Bengaluru
- Data period: 5 October to 1 November 2026
- Review frequency: Weekly
- Data type: Simulated data
- Dashboard size: 1300 x 1200 pixels

## 2. Business Objective

Identify underperforming dark-store clusters, hour bands
and product categories to support targeted operational
improvements instead of adding riders everywhere.

## 3. KPI Definition

SLA Compliance (%) =
(Orders delivered within 10 minutes / Total delivered orders) × 100

- Delivery time must be <= 10 minutes.
- Cancelled orders are excluded.
- Target: At least 80% compliance in every cluster and hour band.
- Overall compliance: 79.01%.
- First 7 days: 80.97%.
- Last 7 days: 76.14%.
- Decline: 4.83 percentage points.

## 4. Data Sources

- daily_compliance.csv
- cluster_band_cells.csv
- category_compliance.csv
- kpi_summary.csv

All data sources are generated from the SQLite analysis.

## 5. Worksheet Specifications

### W1 - Daily Compliance Trend

- Source: daily_compliance.csv
- Chart type: Line chart
- Columns: Order Date
- Rows: Compliance Pct
- Reference line: 80%
- Annotation 1: First 7 days compliance = 80.97%
- Annotation 2: Last 7 days compliance = 76.14%
- Decline: 4.83 percentage points

Purpose: Identify changes in SLA performance over time.

### W2 - Cluster Band Compliance

- Source: cluster_band_cells.csv
- Chart type: Horizontal bar chart
- Rows: Cell Label
- Columns: Compliance Pct
- Sort: Ascending by compliance
- Color: SLA Status
- Label: Compliance Pct
- Reference line: 80%
- Filters: City and Worst N Filter

Three worst-performing segments:

1. Whitefield - Lunch: 42.63%
2. Andheri - Evening: 48.49%
3. Koramangala - Evening: 59.54%

### W3 - Cluster Band Heatmap

- Source: cluster_band_cells.csv
- Chart type: Square heatmap
- Rows: Cluster
- Columns: Band
- Color: SLA Status
- Label: Compliance Pct
- Filter: City
- Total cells: 24

Color scheme:

- Red: Critical, below 60%
- Amber: Below Target, 60% to below 80%
- Green: Meets Target, 80% or above

Purpose: Identify cluster and hour-band bottlenecks.

### W4 - Category Compliance

- Source: category_compliance.csv
- Chart type: Horizontal bar chart
- Rows: Category
- Columns: Compliance Pct
- Sort: Ascending
- Reference line: 80%
- Label: Compliance Pct

Category results:

| Category | Compliance |
|---|---:|
| Fruits & Vegetables | 62.40% |
| Household | 81.63% |
| Snacks & Beverages | 83.56% |
| Personal Care | 84.57% |
| Dairy & Bread | 84.74% |

Fruits & Vegetables is the lowest-performing category,
17.60 percentage points below the target.

### W5 - KPI Summary

- Source: kpi_summary.csv
- Chart type: Text KPI cards
- Columns: Measure Names
- Text: Measure Values
- Number format: Two decimal places with % suffix

Displayed values:

- Overall Compliance: 79.01%
- First 7 Days: 80.97%
- Last 7 Days: 76.14%

## 6. Calculated Fields

### Cell Label

[Cluster] + " - " + [Band]

### SLA Status

IF [Compliance Pct] < 60 THEN "Critical"
ELSEIF [Compliance Pct] < 80 THEN "Below Target"
ELSE "Meets Target"
END

### Worst N Filter

[Rank Overall] <= [Worst N]

## 7. Parameters and Filters

### Worst N Parameter

- Data type: Integer
- Default value: 3
- Minimum: 1
- Maximum: 24
- Step size: 1
- Applied to: W2

### City Filter

- Values: All, Mumbai, Bengaluru
- Default: All
- Intended scope: W2 and W3

The Worst N parameter uses the overall rank.
Selecting a city may therefore display fewer than N bars.

W1, W4 and W5 remain overall views because their
source CSV files do not contain city-level breakdowns.

## 8. Dashboard Layout

Title: Blinkit Delivery SLA Diagnostic

Subtitle: Mumbai & Bengaluru | Simulated Data

- Top: W5 - KPI Summary
- Middle: W1 - Daily Compliance Trend
- Lower left: W2 - Cluster Band Compliance
- Lower right: W3 - Cluster Band Heatmap
- Bottom: W4 - Category Compliance
- Right side: Filters and parameter controls

## 9. Story Points

Story title: Blinkit SLA Diagnostic - Operations Review

1. Overall SLA compliance is 79.01%.
   View: W5

2. Compliance declined from 80.97% to 76.14%.
   View: W1

3. Whitefield - Lunch is 37.37 percentage points
   below the 80% target.
   View: W3

4. Prioritize Whitefield - Lunch, Andheri - Evening
   and Koramangala - Evening.
   View: W2

5. Fruits & Vegetables has the lowest category
   compliance at 62.40%.
   View: W4

## 10. Validation Checklist

- Verify overall compliance equals 79.01%.
- Verify first 7 days compliance equals 80.97%.
- Verify last 7 days compliance equals 76.14%.
- Verify the three worst-performing segments.
- Verify all 24 cluster-band cells.
- Verify all five product categories.
- Test Worst N with values 3, 5 and 24.
- Test Mumbai and Bengaluru city filters.
- Reset City to All and Worst N to 3.

## 11. Operational Recommendations

- Investigate Whitefield during lunch hours.
- Review rider capacity and picking processes in
  Andheri and Koramangala during evening hours.
- Investigate Fruits & Vegetables handling and
  preparation delays.
- Review cluster-band compliance every week.
- Aim for at least 80% compliance in every segment
  by the end of the next quarter.

These recommendations are hypotheses for operational
investigation, not proven causes of delivery delays.

## 12. Limitations

- All data is simulated.
- The analysis does not represent actual Blinkit operations.
- Compliance patterns do not establish causation.
- The dataset covers only four weeks.
- This written specification is the required deliverable.
- No published Tableau dashboard link is required.
