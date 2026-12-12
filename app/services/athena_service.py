
import time

import boto3
import pandas as pd


AWS_REGION = "us-east-1"
ATHENA_DATABASE = "customer_cur_data"
ATHENA_WORKGROUP = "cost-intelligence-workgroup"


class AthenaService:
    def __init__(
        self,
        region=AWS_REGION,
        database=ATHENA_DATABASE,
        workgroup=ATHENA_WORKGROUP,
    ):
        session = boto3.Session(region_name=region)
        self.client = session.client("athena")
        self.database = database
        self.workgroup = workgroup

    def run_query(self, sql, timeout=120, poll_interval=2):
        response = self.client.start_query_execution(
            QueryString=sql,
            QueryExecutionContext={
                "Database": self.database,
                "Catalog": "AwsDataCatalog",
            },
            WorkGroup=self.workgroup,
        )

        query_id = response["QueryExecutionId"]
        start_time = time.monotonic()

        while True:
            execution = self.client.get_query_execution(
                QueryExecutionId=query_id
            )

            status = execution["QueryExecution"]["Status"]
            state = status["State"]

            if state == "SUCCEEDED":
                return self._get_results(query_id)

            if state in ("FAILED", "CANCELLED"):
                reason = status.get(
                    "StateChangeReason",
                    "No additional error information provided.",
                )
                raise RuntimeError(
                    f"Athena query {state.lower()}: {reason}"
                )

            if time.monotonic() - start_time > timeout:
                self.client.stop_query_execution(
                    QueryExecutionId=query_id
                )
                raise TimeoutError(
                    f"Athena query exceeded the {timeout}-second timeout."
                )

            time.sleep(poll_interval)

    def _get_results(self, query_id):
        paginator = self.client.get_paginator("get_query_results")

        rows = []
        column_names = None

        for page_number, page in enumerate(
            paginator.paginate(QueryExecutionId=query_id)
        ):
            result_set = page["ResultSet"]

            if column_names is None:
                column_names = [
                    column["Name"]
                    for column in result_set["ResultSetMetadata"]["ColumnInfo"]
                ]

            page_rows = result_set["Rows"]

            # Athena includes column headers as the first row.
            # Skip that row on the first page only.
            if page_number == 0 and page_rows:
                page_rows = page_rows[1:]

            for row in page_rows:
                values = [
                    cell.get("VarCharValue")
                    for cell in row["Data"]
                ]

                values.extend(
                    [None] * (len(column_names) - len(values))
                )
                rows.append(values)

        return pd.DataFrame(rows, columns=column_names)
