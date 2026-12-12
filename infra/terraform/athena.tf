resource "aws_athena_workgroup" "cost_intelligence" {
  name        = "cost-intelligence-workgroup"
  description = "Athena workgroup for AWS Cost Intelligence Dashboard"
  state       = "ENABLED"

  configuration {
    enforce_workgroup_configuration = true

    publish_cloudwatch_metrics_enabled = true

    bytes_scanned_cutoff_per_query = 1073741824

    result_configuration {
      output_location = "s3://${module.athena_results_bucket.bucket_name}/query-results/"

      encryption_configuration {
        encryption_option = "SSE_S3"
      }
    }
  }

  tags = local.common_tags
}