
import random
from datetime import datetime
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

random.seed(42)

OUTPUT = Path("data/sample/customer_all.parquet")

# Synthetic demonstration accounts.
payer_account = "999900001111"

linked_accounts = [
    "999900001112",
    "999900001113",
    "999900001114",
]

services = [
    {
        "code": "AmazonEC2",
        "name": "Amazon Elastic Compute Cloud",
        "operation": "RunInstances",
        "min_cost": 2.00,
        "max_cost": 35.00,
    },
    {
        "code": "AmazonS3",
        "name": "Amazon Simple Storage Service",
        "operation": "GetObject",
        "min_cost": 0.05,
        "max_cost": 4.00,
    },
    {
        "code": "AWSLambda",
        "name": "AWS Lambda",
        "operation": "Invoke",
        "min_cost": 0.01,
        "max_cost": 2.00,
    },
]

charge_types = [
    "Usage",
    "DiscountedUsage",
    "SavingsPlanCoveredUsage",
    "Usage",
]

rows = []

for month in range(1, 13):
    year = 2025
    billing_period = datetime(year, month, 1)

    for account in linked_accounts:
        for service in services:
            for day_index, day in enumerate([3, 10, 17, 24]):
                usage_date = datetime(
                    year,
                    month,
                    day,
                    random.choice([1, 8, 13, 20]),
                )

                charge_type = charge_types[day_index]

                cost = round(
                    random.uniform(
                        service["min_cost"],
                        service["max_cost"],
                    ),
                    6,
                )

                rows.append({
                    "year": str(year),
                    "month": f"{month:02d}",
                    "bill_payer_account_id": payer_account,
                    "line_item_usage_account_id": account,
                    "line_item_unblended_cost": cost,
                    "line_item_product_code": service["code"],
                    "line_item_operation": service["operation"],
                    "bill_billing_period_start_date": billing_period,
                    "line_item_usage_start_date": usage_date,
                    "bill_invoice_id": f"SYNTHETIC-{year}-{month:02d}",
                    "line_item_line_item_type": charge_type,
                    "product_product_name": service["name"],
                })

schema = pa.schema([
    ("year", pa.string()),
    ("month", pa.string()),
    ("bill_payer_account_id", pa.string()),
    ("line_item_usage_account_id", pa.string()),
    ("line_item_unblended_cost", pa.float64()),
    ("line_item_product_code", pa.string()),
    ("line_item_operation", pa.string()),
    ("bill_billing_period_start_date", pa.timestamp("us")),
    ("line_item_usage_start_date", pa.timestamp("us")),
    ("bill_invoice_id", pa.string()),
    ("line_item_line_item_type", pa.string()),
    ("product_product_name", pa.string()),
])

table = pa.Table.from_pylist(rows, schema=schema)

metadata = {
    b"dataset_type": b"synthetic_demonstration_data",
    b"actual_aws_billing": b"false",
    b"generated_for": b"AWS Cost Intelligence Dashboard",
}

table = table.replace_schema_metadata(metadata)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

pq.write_table(
    table,
    OUTPUT,
    compression="snappy",
)

print(f"Dataset created: {OUTPUT}")
print(f"Total records: {table.num_rows}")
print(f"Total columns: {table.num_columns}")
print(f"File size: {OUTPUT.stat().st_size:,} bytes")
