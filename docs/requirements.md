# Blinkit Delivery SLA Diagnostic — Requirements and KPI Definition

## 1. Business Context

The regional operations director has observed declining 10-minute delivery compliance in Mumbai and Bengaluru. The current weekly city-wide compliance figures do not identify the specific dark-store clusters, operating hours or product categories that require intervention.

The objective is to develop a weekly diagnostic that supports targeted staffing, rider allocation and promotional decisions.

All data used in this project is simulated for educational purposes and does not describe actual Blinkit operations.

## 2. Stakeholder Grid

| Stakeholder | Interest | Influence | Quadrant | Engagement action |
|---|---|---|---|---|
| Regional Operations Director | Cares a lot | Can change, approve or block | Manage Closely | Confirm KPI definition and review findings weekly |
| Dark-store Managers | Cares a lot | Can change, approve or block | Manage Closely | Validate operational context and agree cluster-level actions |
| Rider-fleet Lead | Cares a lot | Can change, approve or block | Manage Closely | Review staffing requirements by cluster and hour band |
| Data Team | Cares a lot | Can change, approve or block | Manage Closely | Validate data quality, delivery times and KPI calculations |
| Finance Team | Cares less | Can change, approve or block | Keep Satisfied | Review proposed staffing costs and resource allocations |
| Category Team | Cares a lot | Cannot change the work | Keep Informed | Share category-level compliance findings |
| Customer Support Representatives | Cares a lot | Cannot change the work | Keep Informed | Share recurring delivery complaints and relevant findings |
| General Administration Team | Cares less | Cannot change the work | Monitor | Provide updates when necessary |

### Official Number Ownership

- The Data Team is the proposed custodian of official delivery timestamps, delivery durations and order statuses.
- The Regional Operations Director owns the official compliance KPI and its business definition.
- The Rider-fleet Lead and Dark-store Managers provide operational validation.

These ownership assignments are proposed for this exercise and must be confirmed before operational use.

## 3. Questions and Playback

| Original question | Improved open-ended question | Why the original was poor |
|---|---|---|
| Do you want a bar chart or a line chart? | What decisions do you need to make when reviewing delivery performance? | It focuses on chart selection rather than the business problem. |
| Should it be real-time? | How frequently do you review delivery performance, and when can you act on the findings? | It assumes that real-time information may be necessary without establishing the decision frequency. |
| Do you need every late order listed? | What level of detail helps you identify where delivery performance requires intervention? | It assumes that individual orders are useful instead of identifying the appropriate level of analysis. |

### Playback

The director initially requested a real-time dashboard listing every late order across all stores. However, her actual need is to identify underperforming clusters and hour bands during the weekly operations review so that riders and staff can be allocated more effectively and promotions can be adjusted where necessary. The proposed solution is a weekly delivery SLA diagnostic with cluster-level, hour-band and category-level compliance, ranked bottlenecks and daily trends.

## 4. Ask → Need → Build

| Ask | Need | Build |
|---|---|---|
| Real-time dashboard | Identify problems before they continue into subsequent review periods | Weekly compliance dashboard |
| Every late order | Identify clusters that require operational intervention | Ranked cluster-band compliance view |
| Performance across all stores | Compare delivery performance across cities and clusters | City filter and cluster-level analysis |
| Delivery performance information | Understand when compliance is weakest | Hour-band segmentation and daily trend |
| Identify delivery problems | Understand whether certain categories have lower compliance | Category compliance comparison |

### Need Statement

The Regional Operations Director needs to identify underperforming dark-store clusters and hour bands weekly so that staffing, rider allocation and promotional decisions can be targeted effectively.

## 5. KPI Definition

| Field | Definition |
|---|---|
| Name | Sub-10-Minute Compliance |
| Definition | Percentage of delivered orders completed within 10 minutes, including orders delivered in exactly 10 minutes |
| Question answered | What percentage of delivered orders meet the 10-minute delivery promise? |
| Formula | 100 × number of delivered orders with delivery_minutes <= 10 / total number of delivered orders |
| Counted on | Delivered orders only; cancelled orders are excluded |
| Date used | order_date |
| Cut by | City, cluster, hour band, product category and order date |
| Target | At least 80% compliance in every cluster and every hour band |
| Deadline | End of the next quarter |
| Starting point | 79.01% SLA compliance (4,437 on-time deliveries out of 5,616 delivered orders), verified in Part B Task 3(a). |
| Owner | Regional Operations Director |
| Source | orders table in blinkit_sla.db |

### SQL Calculation

SUM(within_sla) * 100.0 / COUNT(delivery_minutes)

Cancelled orders have NULL delivery_minutes and NULL within_sla and therefore do not contribute to the numerator or denominator.

### Boundary Note

### Boundary Note

The official SLA definition includes orders delivered in exactly 10 minutes. Part B Task 3(a), using `02_aggregation_joins.sql`, establishes an overall compliance of 79.01% under the `delivery_minutes <= 10` rule, compared with 57.75% under the alternative `delivery_minutes < 10` rule.

The difference between the two rounded figures is 21.26 percentage points. This substantial difference demonstrates why the SLA boundary must be explicitly documented and applied consistently across SQL queries, spreadsheet formulas, dashboard views and reports.

Both calculations use delivered orders only. Cancelled orders are excluded from the denominator. The official KPI remains 79.01%, measured against the target of at least 80% in every cluster and hour band.
## 6. Decision Log

| Date | Decision | Roles involved in proposed agreement | Why it matters |
|---|---|---|---|
| 2026-12-03 | Include orders delivered in exactly 10 minutes in SLA compliance | Regional Operations Director, Data Team | Ensures a consistent interpretation of the delivery promise |
| 2026-12-03 | Exclude cancelled orders from the compliance denominator | Regional Operations Director, Data Team | Prevents orders without delivery durations from distorting compliance |
| 2026-12-03 | Use weekly reporting rather than real-time monitoring | Regional Operations Director, Rider-fleet Lead | Aligns reporting frequency with operational decision-making |
| 2026-12-03 | Segment compliance by cluster, hour band and category | Regional Operations Director, Dark-store Managers, Data Team | Enables targeted interventions rather than city-wide resource increases |

These entries document decisions for the simulated project scenario, not actual stakeholder meetings.

## 7. Out of Scope

- Real-time dashboard refresh: The director makes decisions during weekly reviews.
- Individual late-order monitoring: The primary objective is identifying segment-level performance problems.
- Rider tracking and GPS monitoring: Location and rider-level data are unavailable.
- Root-cause confirmation: The dataset does not include staffing, traffic, weather, inventory or picking-time information.
- Automated staffing allocation: The diagnostic supports decisions but does not implement operational changes.
