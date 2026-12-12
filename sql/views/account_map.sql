-- Source: docs/define-schema-athena.md
-- Purpose: Map each linked account ID to an account name placeholder.
-- Note: The source query uses the account ID for both account_id and account_name.
CREATE OR REPLACE VIEW account_map AS
SELECT DISTINCT
    "line_item_usage_account_id" AS "account_id",
    "line_item_usage_account_id" AS "account_name"
FROM
    customer_cur_data.customer_all;
