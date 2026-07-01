import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

# ==========================================================
# Add scripts folder to Python path
# ==========================================================

sys.path.append(str(Path(__file__).resolve().parent.parent / "scripts"))

from db import engine


# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="NYC Taxi Analytics Dashboard",
    page_icon="🚖",
    layout="wide"
)

st.title("🚖 NYC Taxi Analytics Dashboard")
st.caption("Analysis Period: January 2023 – February 2023")

try:

    # ==========================================================
    # KPI Query
    # ==========================================================

    kpi_query = """
        SELECT
            COUNT(*) AS total_trips,
            ROUND(SUM(total_amount),2) AS total_revenue,
            ROUND(SUM(trip_distance),2) AS total_distance,
            ROUND(
                AVG(fare_amount / NULLIF(trip_distance,0)),
                2
            ) AS avg_fare_per_mile
        FROM fact_taxi_trip
        WHERE trip_distance > 0;
    """

    kpi_df = pd.read_sql(kpi_query, engine)

    total_trips = kpi_df.loc[0, "total_trips"]
    total_revenue = kpi_df.loc[0, "total_revenue"]
    total_distance = kpi_df.loc[0, "total_distance"]
    avg_fare = kpi_df.loc[0, "avg_fare_per_mile"]

    # ==========================================================
    # Revenue by Payment Type
    # ==========================================================

    payment_query = """
        SELECT p.payment_type_name,ROUND(SUM(f.total_amount),2) AS total_revenue
        FROM fact_taxi_trip f
        JOIN dim_payment_type p
            ON f.payment_type_id = p.payment_type_id
        GROUP BY p.payment_type_name
        ORDER BY total_revenue DESC;
    """

    payment_df = pd.read_sql(payment_query, engine)

    payment_df.rename(
        columns={
            "payment_type_name": "Payment Type",
            "total_revenue": "Total Revenue ($)"
        },
        inplace=True
    )

    # ==========================================================
    # Peak Hours
    # ==========================================================

    peak_query = """
        SELECT
            CASE
                WHEN t.hour = 0 THEN '12 AM'
                WHEN t.hour < 12 THEN CONCAT(t.hour,' AM')
                WHEN t.hour = 12 THEN '12 PM'
                ELSE CONCAT(t.hour - 12,' PM')
            END AS peak_hour,
            COUNT(*) AS total_rides,
            t.hour AS sort_order
        FROM fact_taxi_trip f
        JOIN dim_time t
            ON f.pickup_time_id = t.time_id
        GROUP BY t.hour
        ORDER BY sort_order;
    """

    peak_df = pd.read_sql(peak_query, engine)

    peak_df = peak_df.drop(columns=["sort_order"])

    # ==========================================================
    # KPI Section
    # ==========================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🚕 Total Taxi Trips",
            f"{total_trips:,}"
        )

    with col2:
        st.metric(
            "💰 Total Revenue",
            f"${total_revenue:,.2f}"
        )

    with col3:
        st.metric(
            "🛣️ Total Distance",
            f"{total_distance:,.2f} Miles"
        )

    with col4:
        st.metric(
            "💵 Avg Fare per Mile",
            f"${avg_fare:,.2f}"
        )

    st.divider()

    # ==========================================================
    # Charts
    # ==========================================================

    chart1, chart2 = st.columns(2)

    # ----------------------------------------------------------
    # Revenue by Payment Type
    # ----------------------------------------------------------

    with chart1:

        st.subheader("Revenue by Payment Type")

        revenue_fig = px.bar(
            payment_df,
            x="Payment Type",
            y="Total Revenue ($)",
            text="Total Revenue ($)",
            color="Payment Type"
        )

        revenue_fig.update_traces(
            texttemplate="$%{y:,.0f}",
            textposition="outside"
        )

        revenue_fig.update_layout(
            showlegend=False,
            xaxis_title="Payment Type",
            yaxis_title="Revenue ($)"
        )

        st.plotly_chart(
            revenue_fig,
            width="stretch"
        )

    # ----------------------------------------------------------
    # Taxi Trips by Hour of Day
    # ----------------------------------------------------------

    with chart2:

        st.subheader("Taxi Trips by Hour of Day")

        peak_fig = px.line(
            peak_df,
            x="peak_hour",
            y="total_rides",
            markers=True
        )

        peak_fig.update_traces(
            line_width=3
        )

        peak_fig.update_layout(
            xaxis_title="Hour of Day",
            yaxis_title="Number of Taxi Trips"
        )

        peak_fig.update_yaxes(
            tickformat=","
        )

        st.plotly_chart(
            peak_fig,
            width="stretch"
        )

except Exception as ex:

    st.error(f"Dashboard Error: {ex}")