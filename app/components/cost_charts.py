
import pandas as pd
import plotly.express as px
import streamlit as st


def display_monthly_spending(df: pd.DataFrame):
    """
    Display monthly AWS spending as an interactive Plotly chart.

    Expected columns:
        billing_month
        monthly_spend
    """

    if df.empty:
        st.warning("No monthly spending data is available.")
        return

    chart_data = df.copy()

    chart_data["billing_month"] = pd.to_datetime(
        chart_data["billing_month"]
    )

    chart_data["monthly_spend"] = pd.to_numeric(
        chart_data["monthly_spend"],
        errors="coerce"
    )

    chart_data = chart_data.dropna(
        subset=["billing_month", "monthly_spend"]
    )

    chart_data = chart_data.sort_values("billing_month")

    chart_data["month_label"] = (
        chart_data["billing_month"].dt.strftime("%b %Y")
    )

    fig = px.bar(
        chart_data,
        x="month_label",
        y="monthly_spend",
        title="Monthly AWS Spending",
        labels={
            "month_label": "Billing Month",
            "monthly_spend": "Spending (USD)",
        },
        text_auto=".2f",
    )

    fig.update_traces(
        hovertemplate=(
            "%{x}<br>"
            "Spending: $%{y:,.2f}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        template="plotly_dark",
        xaxis_title="Billing Month",
        yaxis_title="Spending (USD)",
        yaxis_tickprefix="$",
        yaxis_tickformat=",.2f",
        showlegend=False,
        height=450,
        margin=dict(l=20, r=20, t=60, b=20),
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
