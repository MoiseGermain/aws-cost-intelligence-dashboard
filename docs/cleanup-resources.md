# AWS Cost Intelligence Dashboard: Cleanup Guide

Use this guide to remove resources created specifically for this project. Resource names below are examples taken from the original workshop instructions. Your account may use different names.

> **Safety first:** Confirm the AWS account ID, Region, resource name, and project ownership before deleting anything. Do not delete resources that belong to other workloads. Take a backup of any data you want to retain. Some deletions are irreversible.

## 1. Review the resources

Before cleanup, identify the resources created for this project:

- Amazon QuickSight dashboards, analyses, data sources, and SPICE capacity.
- AWS Glue databases, tables, and crawlers.
- Amazon Athena workgroups and query-result files.
- S3 buckets containing CUR exports, sample data, or Athena query results.
- AWS Cost and Usage Reports (CUR) created for this project.
- AWS Budgets, Cost Anomaly Detection monitors, and related subscriptions.
- CloudWatch billing alarms, if created for this project.
- Temporary AWS CloudShell files.

Record the resource names, account, and Region. The workshop examples include `CostOpMonitor`, `Zero-Spend Budget`, `CW_Billing_Alarm`, `customer_cur_data`, `Crawler-Demo`, and `CostReportDemo`. Do not assume these names exist in your account.

## 2. Remove QuickSight resources

If you no longer need the project dashboards:

1. Open Amazon QuickSight in the AWS account and Region used for the project.
2. Review the dashboards, analyses, data sets, and data sources associated with this project.
3. Delete only the project-specific resources that you no longer need.
4. Review SPICE capacity and release unused purchased capacity if applicable.
5. If you decide to terminate the QuickSight account, review the account-level impact first. Termination affects the QuickSight account, not just this project.

Keep screenshots or exports of dashboards before deleting them if you need portfolio evidence.

## 3. Remove Glue and Athena resources

1. In AWS Glue, identify the project-specific crawler, database, tables, and jobs.
2. Delete the project crawler and jobs if they are no longer needed.
3. Delete the project database only after confirming that its catalog objects are no longer needed.
4. In Athena, identify the project workgroup and query-result location.
5. Remove project-specific workgroups or saved queries only if they are no longer needed.

Deleting a Glue crawler or database does not automatically remove the underlying S3 data. Check S3 separately.

## 4. Remove S3 data and buckets

The workshop used buckets with names similar to:

- `demo-curs-[Account-ID]`
- `demo-costso-[Account-ID]`
- `aws-athena-query-results-us-east-1-[Account-ID]`

These are examples only. Identify the actual bucket names in your account.

For each project-owned bucket:

1. Check its contents and confirm that no other workload uses it.
2. Download or retain any data and screenshots you want to keep.
3. Empty the bucket, including object versions and delete markers if versioning is enabled.
4. Delete the bucket only after it is empty and you have verified ownership.

**Do not delete a shared bucket or a bucket containing data needed by another project.**

## 5. Disable project-specific billing reports and monitoring

1. In the Billing and Cost Management console, identify the CUR report created for this project, such as `CostReportDemo`.
2. Delete or disable only that project-specific report if you no longer need future exports.
3. In AWS Budgets, remove the project-specific budget if it is no longer required.
4. In Cost Anomaly Detection, remove the project-specific monitor and notification subscription if they were created solely for this project.
5. In CloudWatch, remove the project-specific billing alarm if it is no longer needed.

Deleting a report does not erase historical billing records maintained by AWS Billing. Review any remaining S3 exports separately.

## 6. Remove temporary CloudShell files

If you uploaded the workshop package to CloudShell, inspect the directory before removing it:

```bash
cd /home/cloudshell-user
ls -la
```

If the listed workshop files are present and are no longer needed, remove only those files:

```bash
rm -rf -- STAMCostOpsSOW STAMCostOpsSOW.zip
```

Do not run broad deletion commands against your home directory.

## 7. Review EC2 and IAM resources

The original workshop cleanup notes mention an EC2 instance, security group, key pair, IAM users, and IAM groups. Delete these only if you personally created them exclusively for this project and have confirmed that no other resource depends on them.

- Terminate only the project EC2 instance.
- Delete its security group only after it is no longer attached to or referenced by another resource.
- Delete a project key pair only if it is no longer needed. Deleting a key pair does not remove copies of private keys already downloaded.
- Review IAM users, groups, roles, and policies individually before deleting them.

**Do not delete your primary administrator, account access, shared IAM roles, or organization membership as part of this project cleanup.** The original workshop notes included organization removal and IAM user/group deletion; those are not routine project cleanup steps and can disrupt account access or other workloads.

## 8. Verify cleanup

After cleanup:

- Confirm project EC2 instances are terminated.
- Confirm project S3 buckets and objects are removed only where intended.
- Confirm project Glue, Athena, and QuickSight resources are removed or retained intentionally.
- Confirm project CUR exports, budgets, monitors, and alarms are disabled or deleted as intended.
- Review the AWS Billing console for ongoing charges.
- Check other Regions if you deployed resources outside the primary Region.

AWS billing data and cost information may take time to reflect resource changes. Do not assume that deleting resources immediately removes all charges already incurred.

## Cleanup record

Record the following in your project notes:

| Item | Value |
|---|---|
| AWS account (masked) | |
| Region(s) checked | |
| Cleanup date | |
| Resources deleted | |
| Resources intentionally retained | |
| Remaining charges or dependencies | |

