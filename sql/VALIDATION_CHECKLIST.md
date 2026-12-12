# Athena SQL Validation Checklist

Use this checklist before treating a view as ready for dashboard use. Check items only after completing them in the target AWS account and Athena workgroup. Static review alone does not establish runtime validation.

## Environment and source data

- [ ] Confirm the AWS account and Region are the intended environment.
- [ ] Confirm the Athena workgroup and query-results S3 location are configured.
- [ ] Confirm database `customer_cur_data` exists.
- [ ] Confirm table `customer_all` exists and points to the intended CUR data.
- [ ] Confirm the table schema contains every column referenced by the SQL files.
- [ ] Confirm the CUR delivery is complete for the billing periods being analyzed.

## SQL structure

- [ ] Run each `.sql` file individually in Athena.
- [ ] Confirm each `CREATE OR REPLACE VIEW` statement completes successfully.
- [ ] Confirm grouped queries list only non-aggregated expressions in `GROUP BY`.
- [ ] Confirm every selected non-aggregated expression is represented in the grouping.
- [ ] Confirm aliases describe the calculation actually performed (for example, `unblended_cost` is not labeled `amortized_cost`).
- [ ] Confirm date truncation units and billing-period fields match the intended reporting grain.
- [ ] Confirm filters match the intended products, operations, charge types, and date scope.

## Data quality and reconciliation

- [ ] Query each view with a small `LIMIT` to inspect its output columns and sample rows.
- [ ] Check for unexpected NULL values in account IDs, dates, product names, and cost fields.
- [ ] Compare row counts and totals against the source CUR table for the same filters and period.
- [ ] Check whether credits, refunds, taxes, fees, discounts, and Savings Plan or Reserved Instance adjustments are represented as intended.
- [ ] Confirm the account mapping uses a real account-name source if human-readable names are required. The current `account_map` uses the account ID as the `account_name` placeholder.
- [ ] Confirm the `compute_savings_plan_eligible_spend` view's EC2 `RunInstances` filter is sufficient for the intended analysis. The query alone does not prove comprehensive Compute Savings Plan eligibility.
- [ ] Confirm the `s3_view` output is understood to cover AmazonS3 only; it does not include Glacier with its current predicate.

## Dashboard readiness and evidence

- [ ] Confirm QuickSight or the selected BI tool can see the views through the intended catalog/database.
- [ ] Validate dashboard totals against Athena query results for matching filters and periods.
- [ ] Record the AWS account/Region, workgroup, test date, CUR period, and query execution results without exposing account IDs or other sensitive values publicly.
- [ ] Record any failed checks and remediation before marking validation complete.

## Current repository status

- [x] Static review of the five extracted SQL files completed.
- [x] Corrected invalid aggregate ordinals in the `GROUP BY` clauses for the compute savings and S3 views.
- [x] Removed redundant `SELECT DISTINCT` from grouped views.
- [x] Renamed the EC2 cost output from `amortized_cost` to `unblended_cost` to match the source expression.
- [ ] Execute all five views in Athena against the intended CUR table.
- [ ] Complete data-quality and reconciliation checks.
- [ ] Validate dashboard outputs against Athena.

**Important:** The checked items above describe repository-level static work only. The unchecked runtime and data-quality items require execution in the user's AWS environment. Do not claim successful Athena execution until evidence is captured.
