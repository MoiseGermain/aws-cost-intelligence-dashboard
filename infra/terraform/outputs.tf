output "cur_data_bucket_name" {
  description = "Private S3 bucket intended for CUR and sample billing data."
  value       = module.cur_data_bucket.bucket_name
}

output "cur_data_bucket_arn" {
  description = "ARN of the CUR and sample billing data bucket."
  value       = module.cur_data_bucket.bucket_arn
}

output "athena_results_bucket_name" {
  description = "Private S3 bucket for Athena query results."
  value       = module.athena_results_bucket.bucket_name
}

output "athena_results_bucket_arn" {
  description = "ARN of the Athena query results bucket."
  value       = module.athena_results_bucket.bucket_arn
}
