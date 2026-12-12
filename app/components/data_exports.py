
from datetime import datetime, timezone
import re

import pandas as pd
import streamlit as st


def safe_filename(value):
    """Convert filter values into filename-safe text."""
    value = str(value).strip()
    value = re.sub(r"[^A-Za-z0-9_-]+", "_", value)
    return value.strip("_") or "all"


def prepare_export(df, filters):
    """Format a report and include export metadata."""

    export_df = df.copy()

    # Round numeric spending columns to two decimals.
    for column in export_df.columns:
        if "spend" in column.lower() or "cost" in column.lower():
            export_df[column] = pd.to_numeric(
                export_df[column],
                errors="coerce",
            ).round(2)

    export_df.insert(
        0,
        "dataset_notice",
        "Synthetic demonstration data, not actual AWS billing",
    )

    export_df.insert(
        1,
        "exported_at_utc",
        datetime.now(timezone.utc).isoformat(),
    )

    export_df.insert(
        2,
        "billing_month_filter",
        filters["month"],
    )

    export_df.insert(
        3,
        "aws_service_filter",
        filters["service"],
    )

    export_df.insert(
        4,
        "linked_account_filter",
        filters["account"],
    )

    return export_df


def display_csv_exports(
    monthly_df,
    service_df,
    account_df,
    savings_monthly_df,
    savings_account_df,
    selected_month,
    selected_service,
    selected_account,
):
    """Display downloadable CSV reports."""

    filters = {
        "month": selected_month,
        "service": selected_service,
        "account": selected_account,
    }

    filename_suffix = (
        f"{safe_filename(selected_month)}_"
        f"{safe_filename(selected_service)}_"
        f"{safe_filename(selected_account)}"
    )

    reports = [
        (
            "Monthly Spending CSV",
            monthly_df,
            "monthly_aws_spending",
        ),
        (
            "Service Spending CSV",
            service_df,
            "aws_service_spending",
        ),
        (
            "Account Spending CSV",
            account_df,
            "aws_account_spending",
        ),
        (
            "Monthly EC2 Estimate CSV",
            savings_monthly_df,
            "ec2_monthly_spend_estimate",
        ),
        (
            "EC2 Account Estimate CSV",
            savings_account_df,
            "ec2_account_spend_estimate",
        ),
    ]

    st.subheader("Download Reports")

    st.caption(
        "Download filtered synthetic demonstration data. "
        "Dollar amounts are rounded to two decimal places."
    )

    columns = st.columns(3)

    for index, (label, df, filename) in enumerate(reports):
        formatted_df = prepare_export(df, filters)

        csv_data = formatted_df.to_csv(
            index=False,
        ).encode("utf-8")

        with columns[index % 3]:
            st.download_button(
                label=label,
                data=csv_data,
                file_name=f"{filename}_{filename_suffix}.csv",
                mime="text/csv",
                use_container_width=True,
                key=f"download_{filename}",
            )
