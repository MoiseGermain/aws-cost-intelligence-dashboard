resource "aws_glue_catalog_database" "customer_cur_data" {
  name        = "customer_cur_data"
  description = "AWS Cost Intelligence Dashboard billing data catalog"
}