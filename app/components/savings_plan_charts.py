
import pandas as pd
import plotly.express as px
import streamlit as st


def display_savings_plan_analysis(monthly_df, account_df):
    """
    Display estimated EC2 RunInstances spend by month
    and linked AWS account.

    This is not a definitive AWS Savings Plans eligibility calculation.
    """

    st.subheader("Compute Savings Plan Analysis")

    st.info(
        "This analysis uses synthetic EC2 RunInstances spending "
        "as an eligible-spend estimate. It does not confirm actual "
        "AWS Savings Plans eligibility or calculate potential savings."
    )

    if monthly_df.empty:
        st.warning("No monthly eligible-spend data is available.")
        return

    monthly = monthly_df.copy()

    monthly["month"] = pd.to_numeric(
        monthly["month"],
        errors="coerce"
    )

    monthly["eligible_spend"] = pd.to_numeric(
        monthly["eligible_spend"],
        errors="coerce"
    )

    monthly = monthly.dropna(
        subset=["month", "eligible_spend"]
    )

    monthly = monthly.sort_values("month")

    month_names = {
        1: "Jan", 2: "Feb", 3: "Mar",
        4: "Apr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Aug", 9: "Sep",
        10: "Oct", 11: "Nov", 12: "Dec",
    }

    monthly["month_label"] = monthly["month"].map(
        lambda value: month_names.get(int(value), str(value))
    )

    total_estimate = monthly["eligible_spend"].sum()

    st.metric(
        "Total EC2 RunInstances Spend Estimate",
        f"${total_estimate:,.2f}",
    )

    fig = px.bar(
        monthly,
        x="month_label",
        y="eligible_spend",
        title="Monthly EC2 RunInstances Spend Estimate",
        labels={
            "month_label": "Month",
            "eligible_spend": "Estimated Spend (USD)",
        },
        text_auto=".2f",
    )

    fig.update_traces(
        hovertemplate=(
            "%{x}<br>"
            "Estimated spend: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=400,
        yaxis_tickprefix="$",
        yaxis_tickformat=",.2f",
        showlegend=False,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.subheader("Estimated Spend by Linked Account")

    if account_df.empty:
        st.warning("No account-level estimate is available.")
        return

    accounts = account_df.copy()

    accounts["eligible_spend"] = pd.to_numeric(
        accounts["eligible_spend"],
        errors="coerce"
    )

    accounts = accounts.dropna(
        subset=["linked_account_id", "eligible_spend"]
    )

    accounts["linked_account_id"] = (
        accounts["linked_account_id"].astype(str)
    )

    accounts = accounts.sort_values(
        "eligible_spend",
        ascending=False,
    )

    account_fig = px.bar(
        accounts,
        x="linked_account_id",
        y="eligible_spend",
        title="EC2 RunInstances Spend Estimate by Account",
        labels={
            "linked_account_id": "Linked Account ID",
            "eligible_spend": "Estimated Spend (USD)",
        },
        text_auto=".2f",
    )

    account_fig.update_layout(
        template="plotly_dark",
        height=400,
        yaxis_tickprefix="$",
        yaxis_tickformat=",.2f",
        showlegend=False,
    )

    st.plotly_chart(
        account_fig,
        use_container_width=True,
    )

    st.subheader("Monthly Estimate Details")

    display_data = monthly[
        ["month_label", "eligible_spend"]
    ].copy()

    display_data["eligible_spend"] = display_data[
        "eligible_spend"
    ].map(lambda value: f"${value:,.2f}")

    display_data = display_data.rename(
        columns={
            "month_label": "Month",
            "eligible_spend": "Estimated EC2 Spend",
        }
    )

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True,
    )
