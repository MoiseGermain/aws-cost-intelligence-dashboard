data "aws_caller_identity" "current" {}

resource "random_id" "suffix" {
  byte_length = 4
}

locals {
  name_prefix = "${var.project_name}-${data.aws_caller_identity.current.account_id}-${random_id.suffix.hex}"
  common_tags = merge(var.common_tags, {
    Project   = "AWS Cost Intelligence Dashboard"
    ManagedBy = "Terraform"
  })
}

module "cur_data_bucket" {
  source      = "./modules/secure_bucket"
  bucket_name = "${local.name_prefix}-cur-data"
  tags        = local.common_tags
}

module "athena_results_bucket" {
  source      = "./modules/secure_bucket"
  bucket_name = "${local.name_prefix}-athena-results"
  tags        = local.common_tags
}
