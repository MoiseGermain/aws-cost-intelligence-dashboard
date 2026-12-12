-- Source: docs/define-schema-athena.md
-- Purpose: Aggregate EC2 RunInstances unblended cost by hour and account.
-- Note: This query sums line_item_unblended_cost; it does not calculate amortized cost.
CREATE OR REPLACE VIEW ec2_running_cost AS
SELECT
    "year",
    "month",
    "bill_billing_period_start_date" AS "billing_period",
    DATE_TRUNC('hour', "line_item_usage_start_date") AS "usage_date",
    "bill_payer_account_id" AS "payer_account_id",
    "line_item_usage_account_id" AS "linked_account_id",
    SUM("line_item_unblended_cost") AS "unblended_cost"
FROM
    customer_cur_data.customer_all
WHERE
    "line_item_product_code" = 'AmazonEC2'
    AND "line_item_operation" LIKE '%RunInstances%'
GROUP BY 1, 2, 3, 4, 5, 6;
