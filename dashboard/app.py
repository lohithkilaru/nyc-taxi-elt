"""NYC Taxi dashboard: home page."""

import streamlit as st
from db import run_query

st.set_page_config(page_title="NYC Taxi Trips", page_icon="🚕", layout="wide")

st.title("🚕 NYC Taxi Trips")
st.caption("12 months of yellow and green taxi trips, modeled in dbt on Snowflake.")

totals = run_query(
    """
    select
        count(*) as total_trips,
        sum(total_amount) as total_revenue,
        avg(total_amount) as avg_revenue_per_trip
    from fct_trips
    """
)

col1, col2, col3 = st.columns(3)
col1.metric("Trips", f"{totals['total_trips'][0]:,.0f}")
col2.metric("Revenue", f"${totals['total_revenue'][0]:,.0f}")
col3.metric("Avg revenue per trip", f"${totals['avg_revenue_per_trip'][0]:,.2f}")
