-- Source: docs/define-schema-athena.md
-- Purpose: Aggregate EC2 RunInstances unblended spend by month and account.
-- Scope note: This source query filters EC2 RunInstances. It does not independently
-- establish eligibility for every Compute Savings Plan-covered service or usage type.
CREATE OR REPLACE VIEW compute_savings_plan_eligible_spend AS
SELECT
    "year",
    "month",
    "bill_payer_account_id" AS "payer_account_id",
    "line_item_usage_account_id" AS "linked_account_id",
    SUM("line_item_unblended_cost") AS "unblended_cost"
FROM
    customer_cur_data.customer_all
WHERE
    "line_item_product_code" = 'AmazonEC2'
    AND "line_item_operation" LIKE '%RunInstances%'
GROUP BY 1, 2, 3, 4;
