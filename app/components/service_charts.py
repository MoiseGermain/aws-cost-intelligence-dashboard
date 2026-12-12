
import pandas as pd
import plotly.express as px
import streamlit as st


def display_service_spending(df: pd.DataFrame):
    """
    Display AWS spending by service using an interactive
    pie chart and a detailed spending table.

    Expected columns:
        product_name
        service_spend
    """

    if df.empty:
        st.warning("No service spending data is available.")
        return

    chart_data = df.copy()

    chart_data["service_spend"] = pd.to_numeric(
        chart_data["service_spend"],
        errors="coerce"
    )

    chart_data = chart_data.dropna(
        subset=["product_name", "service_spend"]
    )

    chart_data = chart_data.sort_values(
        "service_spend",
        ascending=False
    )

    st.subheader("Spending by AWS Service")

    fig = px.pie(
        chart_data,
        names="product_name",
        values="service_spend",
        title="AWS Spending Distribution",
        hole=0.45,
    )

    fig.update_traces(
        textposition="inside",
        textinfo="label+percent",
        hovertemplate=(
            "%{label}<br>"
            "Spending: $%{value:,.2f}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        ),
    )

    fig.update_layout(
        template="plotly_dark",
        height=450,
        legend_title="AWS Service",
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Service Spending Details")

    table_data = chart_data.copy()

    table_data["service_spend"] = table_data[
        "service_spend"
    ].map(lambda value: f"${value:,.2f}")

    table_data = table_data.rename(
        columns={
            "product_name": "AWS Service",
            "service_spend": "Total Spending",
        }
    )

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True,
    )
