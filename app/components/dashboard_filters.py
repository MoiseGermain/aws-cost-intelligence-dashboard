
import streamlit as st


def display_dashboard_filters(months, services, accounts):
    """
    Display interactive dashboard filters.

    Returns:
        selected_month
        selected_service
        selected_account
    """

    st.subheader("Dashboard Filters")

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_month = st.selectbox(
            "Billing Month",
            options=["All Months"] + list(months),
        )

    with col2:
        selected_service = st.selectbox(
            "AWS Service",
            options=["All Services"] + list(services),
        )

    with col3:
        selected_account = st.selectbox(
            "Linked Account",
            options=["All Accounts"] + list(accounts),
        )

    return (
        selected_month,
        selected_service,
        selected_account,
    )
