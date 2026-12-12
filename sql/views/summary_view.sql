-- Source: docs/define-schema-athena.md
-- Purpose: Aggregate CUR costs by billing period, usage date, account, charge, and product.
CREATE OR REPLACE VIEW summary_view AS
SELECT
    "year",
    "month",
    "bill_billing_period_start_date" AS "billing_period",
    DATE_TRUNC('day', "line_item_usage_start_date") AS "usage_date",
    "bill_payer_account_id" AS "payer_account_id",
    "line_item_usage_account_id" AS "linked_account_id",
    "bill_invoice_id" AS "invoice_id",
    "line_item_line_item_type" AS "charge_type",
    CASE
        WHEN ("line_item_line_item_type" = 'DiscountedUsage') THEN 'Running_Usage'
        WHEN ("line_item_line_item_type" = 'SavingsPlanCoveredUsage') THEN 'Running_Usage'
        WHEN ("line_item_line_item_type" = 'Usage') THEN 'Running_Usage'
        ELSE 'non_usage'
    END AS "charge_category",
    "product_product_name" AS "product_name",
    SUM("line_item_unblended_cost") AS "unblended_cost"
FROM
    customer_cur_data.customer_all
GROUP BY 1, 2, 3, 4, 5, 6, 7, 8, 9, 10;
