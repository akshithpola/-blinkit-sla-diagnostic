Blinkit Delivery SLA Diagnostic – Operations Review Report

Reporting Period: 5 October – 1 November 2026
Region: Mumbai and Bengaluru
Audience: Regional Operations Director
Data Source: Simulated data

1. Executive Summary and KPI Definition

SLA compliance is the percentage of delivered orders completed within 10 minutes (delivery_minutes ≤ 10), including exactly 10 minutes. Cancelled orders are excluded from the denominator.

Overall compliance stands at 79.01%, below the 80% target. Compliance declined from 80.97% in the first seven days to 76.14% in the last seven days, a decrease of 4.83 percentage points. Eight out of 24 cluster–hour band segments failed to meet the target.

2. Key Findings

Bottleneck| Compliance
Whitefield – Lunch| 42.63%
Andheri – Evening| 48.49%
Koramangala – Evening| 59.54%
Fruits & Vegetables| 62.40%

Whitefield–Lunch is the most critical segment, followed by Andheri–Evening and Koramangala–Evening. Fruits & Vegetables represents a significant category-level bottleneck.

3. Management Decision and Prioritized Recommendations

Decision: Prioritize targeted operational interventions instead of uniformly increasing rider capacity.

1. Investigate rider availability and demand during the three worst-performing cluster–hour band segments before reallocating resources.
2. Review and optimize picking, inventory placement and packaging processes for Fruits & Vegetables.
3. Assign cluster managers responsibility for corrective actions across all eight underperforming segments.
4. Monitor compliance weekly against the 80% target.

4. Limitations and Verification

The observed findings identify underperformance, not its causes. Rider shortages, picking delays and traffic congestion are possible explanations. However, simulated data and the absence of rider availability, picking-time and traffic measurements prevent causal conclusions.

Spreadsheet statistics, including means, medians, standard deviations and percentiles, require manual verification before interpretation.

5. Repository Evidence

- SQL: "02_aggregation_joins.sql", "03_segments.sql", "04_trend.sql"
- CSV: "cluster_band_cells.csv", "daily_compliance.csv", "category_compliance.csv", "kpi_summary.csv"
- Spreadsheet: "blinkit_sla_statistics.xlsx"

6. Conclusion

Management should prioritize evidence-based interventions in underperforming segments, validate potential root causes and conduct weekly performance reviews. The objective is to achieve at least 80% SLA compliance in every cluster and hour band by the end of the next quarter.

All findings are based on simulated data and do not represent actual Blinkit operations.
