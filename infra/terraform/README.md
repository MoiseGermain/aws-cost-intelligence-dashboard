# Terraform: S3 foundation

This configuration creates two private S3 buckets for the AWS Cost Intelligence Dashboard:

- A bucket reserved for CUR exports and sample billing data.
- A separate bucket for Athena query results.

Both buckets use S3-managed encryption (SSE-S3), bucket versioning, S3 Block Public Access, bucket-owner-enforced object ownership, and a bucket policy that denies insecure transport. `force_destroy` is disabled so Terraform will not automatically empty buckets during destroy.

## Prerequisites

- Terraform 1.5 or later.
- AWS CLI configured with credentials for the intended personal AWS account.
- IAM permissions to create and manage the listed S3 resources, read the caller identity, and create the random suffix.

Use a dedicated AWS profile where possible. Do not put access keys in Terraform files, `.tfvars`, shell history, or Git.

## Review before deployment

1. Confirm the AWS account and Region.
2. Copy `terraform.tfvars.example` to `terraform.tfvars` and set the intended Region and tags.
3. Run `aws sts get-caller-identity --profile YOUR_PROFILE` to verify the account.
4. Set `AWS_PROFILE` to the intended profile in your shell.
5. Run `terraform init` and `terraform fmt -check -recursive`.
6. Run `terraform validate`.
7. Run `terraform plan -out=tfplan` and inspect every proposed resource before applying.
8. Apply only after reviewing and explicitly approving the plan: `terraform apply tfplan`.

Terraform does not configure the CUR delivery bucket policy or enable a CUR report in this stage. Those steps require a separate, account-specific configuration and will be addressed later. The buckets created here are foundational storage locations only.

## State and cleanup

Terraform state can contain sensitive infrastructure metadata. Keep local state and plan files out of Git. For a team or long-lived deployment, configure a secured remote state backend before use. This initial personal-lab scaffold does not create a backend automatically.

`force_destroy = false` is intentional. Before `terraform destroy`, inspect bucket contents and version history. Emptying a bucket is a separate, potentially irreversible action. Do not destroy buckets containing billing records you need to retain.

## Current scope

This stage provisions S3 storage only. It does not deploy Glue, Athena, CUR, QuickSight, sample data, or IAM roles for those services.
