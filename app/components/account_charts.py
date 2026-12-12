
import pandas as pd
import plotly.express as px
import streamlit as st


def display_account_spending(df: pd.DataFrame):
    """
    Display AWS spending by linked account.

    Expected columns:
        linked_account_id
        account_spend
    """

    if df.empty:
        st.warning("No account spending data is available.")
        return

    chart_data = df.copy()

    chart_data["account_spend"] = pd.to_numeric(
        chart_data["account_spend"],
        errors="coerce",
    )

    chart_data = chart_data.dropna(
        subset=["linked_account_id", "account_spend"]
    )

    chart_data["linked_account_id"] = (
        chart_data["linked_account_id"].astype(str)
    )

    chart_data = chart_data.sort_values(
        "account_spend",
        ascending=False,
    )

    st.subheader("Spending by Linked AWS Account")

    fig = px.bar(
        chart_data,
        x="linked_account_id",
        y="account_spend",
        title="AWS Spending by Account",
        labels={
            "linked_account_id": "Linked Account ID",
            "account_spend": "Spending (USD)",
        },
        text_auto=".2f",
    )

    fig.update_traces(
        hovertemplate=(
            "Account: %{x}<br>"
            "Spending: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=450,
        yaxis_tickprefix="$",
        yaxis_tickformat=",.2f",
        showlegend=False,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.subheader("Account Spending Details")

    table_data = chart_data.copy()

    table_data["account_spend"] = table_data[
        "account_spend"
    ].map(lambda value: f"${value:,.2f}")

    table_data = table_data.rename(
        columns={
            "linked_account_id": "Linked Account ID",
            "account_spend": "Total Spending",
        }
    )

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True,
    )
