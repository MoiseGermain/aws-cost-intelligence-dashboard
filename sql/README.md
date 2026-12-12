# Athena SQL Views

This directory contains the five Athena view definitions transcribed from the SQL examples in [`../docs/define-schema-athena.md`](../docs/define-schema-athena.md). Query logic and source column names have been retained from that guide.

## Views

| File | View | Purpose |
|---|---|---|
| `account_map.sql` | `account_map` | Maps linked account IDs to the account-name placeholder used in the source guide. |
| `summary_view.sql` | `summary_view` | Aggregates cost by billing period, usage date, account, charge type, and product. |
| `ec2_running_cost.sql` | `ec2_running_cost` | Aggregates EC2 `RunInstances` cost by hour and account. |
| `compute_savings_plan_eligible_spend.sql` | `compute_savings_plan_eligible_spend` | Aggregates EC2 `RunInstances` spend by month and account. |
| `s3_view.sql` | `s3_view` | Aggregates S3 cost by day and account. |

## Validation

Use [`VALIDATION_CHECKLIST.md`](VALIDATION_CHECKLIST.md) to review SQL structure, confirm Athena execution, perform data-quality checks, and reconcile dashboard totals. The current repository update includes static SQL corrections only; the views have not been executed against the user's Athena environment.

## Prerequisites

- An Athena database named `customer_cur_data`.
- A CUR table named `customer_all` in that database.
- Athena query results configured to write to an S3 location.
- The CUR table schema must contain the columns referenced by the queries.

## Run order

Run each file in Athena Query Editor. The views are independent of one another, so there is no required order. Run them in an environment where the source database and table exist.

## Scope and validation status

These files are based on the five SQL statements documented in `docs/define-schema-athena.md`. Static corrections have been applied to the grouped views, but the statements have **not yet been executed against an Athena table** as part of this repository update. No runtime validation or performance claim is made here.

The repository screenshots also show query-editor examples with additional filters and calculations, including a three-month S3/Glacier storage query and a more detailed EC2 cost query. Those screenshot variants are not included as executable files in this initial extraction because the screenshot text needs a separate transcription and verification pass. They should not be confused with the five documented view definitions above.
