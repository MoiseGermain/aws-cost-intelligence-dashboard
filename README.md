# AWS Cost Intelligence Dashboard

An AWS cost analytics project built with Terraform, Amazon S3, AWS Glue, Amazon Athena, Python, Streamlit, Pandas, and Plotly.

The project demonstrates how AWS billing data can be stored, cataloged, queried, analyzed, and visualized through an interactive dashboard.

**Important:** The current dashboard uses synthetic demonstration billing data. Its cost figures do not represent actual AWS account spending.

## Project Overview

The goal of this project is to build an AWS cost intelligence solution that demonstrates cloud infrastructure provisioning, data engineering, SQL analytics, and dashboard development.

The solution includes:

- Terraform-managed AWS infrastructure.
- Amazon S3 storage for billing data and Athena query results.
- AWS Glue database and crawler for data cataloging.
- Amazon Athena for SQL-based cost analysis.
- Python and Boto3 for AWS service integration.
- Streamlit for interactive dashboard development.
- Pandas for data processing.
- Plotly for interactive visualizations.

## Architecture

The following diagram illustrates the AWS Cost Intelligence Dashboard
architecture, including data ingestion, cataloging, querying,
infrastructure automation, and visualization.

![AWS Cost Intelligence Dashboard Architecture](docs/images/aws-cost-intelligence-architecture.png)

### Data flow

1. Synthetic AWS Cost and Usage Report-style data is generated in Parquet format.
2. Amazon S3 stores the demonstration billing dataset.
3. AWS Glue crawler discovers the dataset and creates a catalog table.
4. Amazon Athena queries the cataloged billing data.
5. SQL views organize spending information for dashboard analysis.
6. A Python application retrieves query results through Boto3.
7. Streamlit displays spending metrics, charts, filters, and downloadable CSV reports.

### Architecture components

| Layer | AWS services and tools | Purpose |
|---|---|---|
| Infrastructure as Code | Terraform | Provision and manage AWS resources |
| Storage | Amazon S3 | Store billing data and query results |
| Data catalog | AWS Glue | Discover and catalog Parquet data |
| Analytics | Amazon Athena | Execute SQL queries |
| Application | Python, Boto3 | Retrieve and process query results |
| Dashboard | Streamlit, Plotly | Display cost analytics |
| Data processing | Pandas, PyArrow | Process and export data |

## Dashboard Features

The Streamlit dashboard provides:

- Total spending KPI.
- Selected billing month spending.
- Linked AWS account count.
- AWS service count.
- Monthly spending visualization.
- Service-level spending breakdown.
- Linked-account spending breakdown.
- EC2 RunInstances spending analysis.
- Filters for billing month, AWS service, and linked account.
- CSV exports for spending summaries and analysis.

### Screenshots

## Dashboard Screenshots

### Dashboard Overview
![AWS Cost Intelligence Dashboard](screenshots/dashboard-overview.png)

### AWS Service Cost Breakdown
![AWS Service Cost Breakdown](screenshots/service-cost-breakdown.png)

### AWS Account Cost Breakdown
![AWS Account Cost Breakdown](screenshots/account-cost-breakdown.png)

### Interactive Dashboard Filters
![Interactive Dashboard Filters](screenshots/dashboard-filters.png)

### CSV Report Exports
![CSV Report Exports](screenshots/csv-exports.png)

All dashboard figures shown above use synthetic demonstration billing data, not actual AWS account spending.

## Synthetic Billing Data

The current dataset is generated locally and uploaded to Amazon S3.

**Dataset:** `data/sample/customer_all.parquet`

- Format: Parquet
- Records: 432
- Billing period: January through December 2025
- Linked accounts: 3
- Services: Amazon EC2, Amazon S3, and AWS Lambda

The dataset metadata explicitly identifies it as synthetic demonstration data and confirms that it is not actual AWS billing information.

Dashboard values must not be interpreted as actual account spending.

## AWS Infrastructure

Terraform provisions the initial AWS infrastructure, including:

- Private S3 bucket for billing data.
- Private S3 bucket for Athena query results.
- AWS Glue database.
- Athena workgroup.
- AWS Glue crawler IAM role and permissions.
- AWS Glue crawler targeting the billing data prefix.

Security configurations include:

- S3 public access blocking.
- S3 bucket versioning.
- Server-side encryption.
- Bucket policies denying insecure transport.
- Restricted S3 access for the Glue crawler.

The infrastructure has been deployed and verified in AWS.

### Terraform directory

`infra/terraform/`

The Terraform configuration includes reusable infrastructure modules, provider configuration, variables, outputs, and resource definitions.

## Athena SQL Analytics

The project includes five SQL views:

| SQL view | Purpose |
|---|---|
| `account_map` | Organize linked-account information |
| `compute_savings_plan_eligible_spend` | Analyze EC2 RunInstances spending |
| `ec2_running_cost` | Analyze EC2 running costs |
| `s3_view` | Analyze Amazon S3 spending |
| `summary_view` | Provide a consolidated billing summary |

All five views were created and successfully validated in Athena.

The Savings Plans analysis is an EC2 RunInstances spending analysis. It is not a definitive determination of Savings Plans eligibility or guaranteed savings.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud provider | Amazon Web Services |
| Infrastructure as Code | Terraform |
| Programming language | Python |
| AWS SDK | Boto3 |
| Data processing | Pandas, PyArrow |
| SQL analytics | Amazon Athena |
| Data catalog | AWS Glue |
| Object storage | Amazon S3 |
| Dashboard | Streamlit |
| Visualization | Plotly |
| Version control | Git, GitHub |

## Repository Structure

```text
aws-cost-intelligence-dashboard/
├── app/
│   ├── components/
│   │   ├── account_charts.py
│   │   ├── cost_charts.py
│   │   ├── dashboard_filters.py
│   │   ├── data_exports.py
│   │   ├── savings_plan_charts.py
│   │   └── service_charts.py
│   ├── services/
│   │   └── athena_service.py
│   └── main.py
├── data/
│   └── sample/
│       ├── customer_all.parquet
│       └── generate_sample_cur.py
├── docs/
├── infra/
│   └── terraform/
├── screenshots/
├── sql/
│   └── views/
├── requirements.txt
├── README.md
└── .gitignore
```

## Prerequisites

- AWS account with permission to access the project resources.
- AWS CLI.
- Terraform.
- Python 3.12 or compatible version.
- AWS credentials configured through an appropriate profile.
- Access to the deployed Athena workgroup and Glue database.

## Running the Dashboard

### 1. Clone the repository

```bash
git clone https://github.com/MoiseGermain/aws-cost-intelligence-dashboard.git
cd aws-cost-intelligence-dashboard
```

### 2. Create a Python virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS authentication

Configure an AWS CLI profile with the necessary permissions.

For example:

```bash
aws configure sso
```

Set the profile:

```bash
export AWS_PROFILE=terraform-admin
```

Verify authentication:

```bash
aws sts get-caller-identity
```

### 5. Launch Streamlit

```bash
streamlit run app/main.py
```

Open the local dashboard:

```text
http://localhost:8501
```

The application expects the configured AWS resources, Athena workgroup, Glue database, and SQL views to be available.

## Cost and Security Considerations

AWS resources can incur charges.

Review costs associated with:

- Amazon S3 storage and requests.
- AWS Glue crawler execution.
- Amazon Athena queries.
- CloudWatch metrics.
- Other enabled AWS services.

Security practices:

- Never commit AWS credentials or access keys.
- Keep Terraform state files out of version control.
- Do not commit sensitive `.tfvars` files.
- Use IAM permissions appropriate to each service.
- Review AWS resources and costs regularly.
- Follow the cleanup documentation before removing infrastructure.

## Current Implementation Status

| Capability | Status |
|---|---|
| Terraform S3 infrastructure | Deployed and verified |
| Athena workgroup | Deployed and verified |
| Glue database | Deployed and verified |
| Glue crawler | Successfully executed |
| Parquet dataset | Generated and uploaded |
| Athena SQL views | Five views created and validated |
| Python Athena integration | Implemented and tested |
| Streamlit dashboard | Implemented and launched |
| Interactive dashboard filters | Implemented and tested |
| CSV exports | Implemented |
| Synthetic dataset validation | Completed |
| Actual AWS billing validation | Not yet completed |
| Automated end-to-end deployment | Not yet implemented |
| Automated infrastructure cleanup | Documentation available; automation not implemented |

## Additional AWS Cost Management Documentation

The `docs/` directory also contains workshop documentation for:

- AWS Cost and Usage Reports.
- AWS Cost Explorer.
- AWS Budgets.
- AWS Cost Anomaly Detection.
- Amazon QuickSight.
- Resource optimization.
- Infrastructure cleanup.

QuickSight is documented as an optional AWS visualization workflow. The implemented application dashboard is Streamlit.

## Future Improvements

- Integrate actual AWS Cost and Usage Reports.
- Improve automated data validation.
- Add more cost optimization recommendations.
- Expand savings analysis beyond EC2 RunInstances.
- Add automated deployment and testing workflows.
- Improve infrastructure cleanup automation.
- Expand dashboard functionality and reporting.

## License

No license has been selected for this repository yet.
