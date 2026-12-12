variable "aws_region" {
  description = "AWS Region in which to create the project buckets."
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Short lowercase project identifier used in resource names and tags."
  type        = string
  default     = "cost-intelligence"

  validation {
    condition     = can(regex("^[a-z0-9-]+$", var.project_name))
    error_message = "project_name may contain only lowercase letters, numbers, and hyphens."
  }
}

variable "common_tags" {
  description = "Additional tags applied to project resources."
  type        = map(string)
  default     = {}
}
