import streamlit as st
import pandas as pd

from services.athena_service import AthenaService
from components.cost_charts import display_monthly_spending
from components.service_charts import display_service_spending
from components.account_charts import display_account_spending
from components.savings_plan_charts import display_savings_plan_analysis
from components.dashboard_filters import display_dashboard_filters
from components.data_exports import display_csv_exports


st.set_page_config(
    page_title="AWS Cost Intelligence Dashboard",
    page_icon="☁️",
    layout="wide",
)

st.title("AWS Cost Intelligence Dashboard")

st.caption(
    "Cloud spending analytics powered by "
    "Amazon Athena, AWS Glue, and Amazon S3."
)

st.warning(
    "Demonstration environment: This dashboard uses synthetic "
    "billing data, not actual AWS account spending."
)


def sql_value(value):
    """Safely quote a string for an Athena SQL literal."""
    return "'" + str(value).replace("'", "''") + "'"


def summary_filters(month, service, account):
    """Build WHERE conditions for summary_view queries."""
    conditions = []

    if month != "All Months":
        conditions.append(
            f"date_format(billing_period, '%Y-%m') = {sql_value(month)}"
        )

    if service != "All Services":
        conditions.append(
            f"product_name = {sql_value(service)}"
        )

    if account != "All Accounts":
        conditions.append(
            f"linked_account_id = {sql_value(account)}"
        )

    return " AND ".join(conditions) if conditions else "1=1"


def savings_filters(month, account):
    """Build WHERE conditions for the EC2 estimate view."""
    conditions = []

    if month != "All Months":
        month_number = month[-2:]
        conditions.append(f"month = {sql_value(month_number)}")

    if account != "All Accounts":
        conditions.append(
            f"linked_account_id = {sql_value(account)}"
        )

    return " AND ".join(conditions) if conditions else "1=1"


@st.cache_data(ttl=300)
def load_filter_options():
    athena = AthenaService()

    months = athena.run_query("""
        SELECT DISTINCT
            date_format(billing_period, '%Y-%m') AS billing_month
        FROM summary_view
        ORDER BY billing_month
    """)

    services = athena.run_query("""
        SELECT DISTINCT product_name
        FROM summary_view
        ORDER BY product_name
    """)

    accounts = athena.run_query("""
        SELECT DISTINCT linked_account_id
        FROM summary_view
        ORDER BY linked_account_id
    """)

    return (
        months["billing_month"].tolist(),
        services["product_name"].tolist(),
        accounts["linked_account_id"].tolist(),
    )


@st.cache_data(ttl=300)
def load_kpis(month, service, account):
    athena = AthenaService()
    where = summary_filters(month, service, account)

    sql = f"""
    SELECT
        SUM(unblended_cost) AS total_spend,
        COUNT(DISTINCT linked_account_id) AS linked_accounts,
        COUNT(DISTINCT product_name) AS aws_services
    FROM summary_view
    WHERE {where}
    """

    return athena.run_query(sql)


@st.cache_data(ttl=300)
def load_monthly_spending(month, service, account):
    athena = AthenaService()
    where = summary_filters(month, service, account)

    sql = f"""
    SELECT
        date_trunc('month', billing_period) AS billing_month,
        SUM(unblended_cost) AS monthly_spend
    FROM summary_view
    WHERE {where}
    GROUP BY 1
    ORDER BY 1
    """

    return athena.run_query(sql)


@st.cache_data(ttl=300)
def load_service_spending(month, service, account):
    athena = AthenaService()
    where = summary_filters(month, service, account)

    sql = f"""
    SELECT
        product_name,
        SUM(unblended_cost) AS service_spend
    FROM summary_view
    WHERE {where}
    GROUP BY product_name
    ORDER BY service_spend DESC
    """

    return athena.run_query(sql)


@st.cache_data(ttl=300)
def load_account_spending(month, service, account):
    athena = AthenaService()
    where = summary_filters(month, service, account)

    sql = f"""
    SELECT
        linked_account_id,
        SUM(unblended_cost) AS account_spend
    FROM summary_view
    WHERE {where}
    GROUP BY linked_account_id
    ORDER BY account_spend DESC
    """

    return athena.run_query(sql)


@st.cache_data(ttl=300)
def load_savings_plan_monthly(month, account):
    athena = AthenaService()
    where = savings_filters(month, account)

    sql = f"""
    SELECT
        month,
        SUM(unblended_cost) AS eligible_spend
    FROM compute_savings_plan_eligible_spend
    WHERE {where}
    GROUP BY month
    ORDER BY month
    """

    return athena.run_query(sql)


@st.cache_data(ttl=300)
def load_savings_plan_accounts(month, account):
    athena = AthenaService()
    where = savings_filters(month, account)

    sql = f"""
    SELECT
        linked_account_id,
        SUM(unblended_cost) AS eligible_spend
    FROM compute_savings_plan_eligible_spend
    WHERE {where}
    GROUP BY linked_account_id
    ORDER BY eligible_spend DESC
    """

    return athena.run_query(sql)


# Load filter options
try:
    months, services, accounts = load_filter_options()

    selected_month, selected_service, selected_account = (
        display_dashboard_filters(months, services, accounts)
    )

except Exception as error:
    st.error(f"Unable to load dashboard filters: {error}")
    st.stop()


# Initialize report DataFrames
monthly_data = pd.DataFrame()
service_data = pd.DataFrame()
account_data = pd.DataFrame()
savings_monthly = pd.DataFrame()
savings_accounts = pd.DataFrame()

# Dashboard KPIs
st.divider()
st.subheader("Dashboard Overview")

try:
    kpis = load_kpis(
        selected_month,
        selected_service,
        selected_account,
    )

    if not kpis.empty and kpis.iloc[0]["total_spend"] is not None:
        data = kpis.iloc[0]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total AWS Spending",
            f"${float(data['total_spend']):,.2f}",
        )

        col2.metric(
            "Billing Month",
            selected_month if selected_month != "All Months"
            else "All Months",
        )

        col3.metric(
            "Linked Accounts",
            int(data["linked_accounts"]),
        )

        col4.metric(
            "AWS Services",
            int(data["aws_services"]),
        )

    else:
        st.info("No spending data matches the selected filters.")

except Exception as error:
    st.error(f"Unable to load KPI data: {error}")


# Monthly spending
st.divider()
st.subheader("Monthly Spending Trends")

try:
    monthly_data = load_monthly_spending(
        selected_month,
        selected_service,
        selected_account,
    )

    display_monthly_spending(monthly_data)

except Exception as error:
    st.error(f"Unable to load monthly spending chart: {error}")


# Service spending
st.divider()
st.subheader("AWS Service Cost Breakdown")

try:
    service_data = load_service_spending(
        selected_month,
        selected_service,
        selected_account,
    )

    display_service_spending(service_data)

except Exception as error:
    st.error(f"Unable to load service spending chart: {error}")


# Account spending
st.divider()
st.subheader("AWS Account Cost Breakdown")

try:
    account_data = load_account_spending(
        selected_month,
        selected_service,
        selected_account,
    )

    display_account_spending(account_data)

except Exception as error:
    st.error(f"Unable to load account spending chart: {error}")


# Savings Plan analysis

st.divider()

try:
    savings_monthly = load_savings_plan_monthly(
        selected_month,
        selected_account,
    )

    savings_accounts = load_savings_plan_accounts(
        selected_month,
        selected_account,
    )

    if selected_service in (
        "All Services",
        "Amazon Elastic Compute Cloud",
    ):
        display_savings_plan_analysis(
            savings_monthly,
            savings_accounts,
        )
    else:
        st.subheader("Compute Savings Plan Analysis")
        st.info(
            "Select All Services or Amazon Elastic Compute Cloud "
            "to view the EC2 RunInstances spend estimate."
        )

except Exception as error:
    st.error(f"Unable to load Savings Plan analysis: {error}")

# CSV exports
st.divider()

try:
    display_csv_exports(
        monthly_data,
        service_data,
        account_data,
        savings_monthly,
        savings_accounts,
        selected_month,
        selected_service,
        selected_account,
)

except Exception as error:
    st.error(f"Unable to generate CSV exports: {error}")
