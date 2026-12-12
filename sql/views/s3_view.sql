-- Source: docs/define-schema-athena.md
-- Purpose: Aggregate S3 unblended cost by day, billing period, and account.
-- Scope note: This view filters AmazonS3 only; Glacier is not included by this predicate.
CREATE OR REPLACE VIEW s3_view AS
SELECT
    "year",
    "month",
    "bill_billing_period_start_date" AS "billing_period",
    DATE_TRUNC('day', "line_item_usage_start_date") AS "usage_date",
    "bill_payer_account_id" AS "payer_account_id",
    "line_item_usage_account_id" AS "linked_account_id",
    "line_item_product_code" AS "product_code",
    SUM("line_item_unblended_cost") AS "unblended_cost"
FROM
    customer_cur_data.customer_all
WHERE
    "line_item_product_code" LIKE '%AmazonS3%'
GROUP BY 1, 2, 3, 4, 5, 6, 7;
