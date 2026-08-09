import streamlit as st
import pandas as pd

df = pd.read_csv("hotel_bookings_data.csv")

# Page settings
st.set_page_config(
    page_title="Hotel Business Analysis",
    page_icon="🏨",
    layout="wide"
)

# Load dataset
df = pd.read_csv("hotel_bookings_data.csv")
# -----------------------------
# SIDEBAR FILTERS
# -----------------------------

st.sidebar.header("🔎 Dashboard Filters")

# Hotel filter
hotel_options = ["All"] + sorted(df["hotel"].dropna().unique().tolist())

selected_hotel = st.sidebar.selectbox(
    "Select Hotel Type",
    hotel_options
)

# Customer type filter
customer_options = ["All"] + sorted(
    df["customer_type"].dropna().unique().tolist()
)

selected_customer = st.sidebar.selectbox(
    "Select Customer Type",
    customer_options
)

# Apply filters
filtered_df = df.copy()

if selected_hotel != "All":
    filtered_df = filtered_df[
        filtered_df["hotel"] == selected_hotel
    ]

if selected_customer != "All":
    filtered_df = filtered_df[
        filtered_df["customer_type"] == selected_customer
    ]

# Title
st.title("🏨 Hotel Business Analysis Dashboard")

st.write(
    "This dashboard analyzes hotel booking patterns, cancellations, "
    "customer behavior and revenue-related metrics."
)

# KPI calculations

# -----------------------------
# FILTERED KPI CALCULATIONS
# -----------------------------

total_bookings = len(filtered_df)

cancelled_bookings = int(
    filtered_df["is_canceled"].sum()
)

if total_bookings > 0:
    cancellation_rate = (
        cancelled_bookings / total_bookings * 100
    )
else:
    cancellation_rate = 0

average_adr = filtered_df["adr"].mean()
# KPI section
st.subheader("📈 Booking Trend by Year")

yearly_bookings = filtered_df.groupby("arrival_date_year").size()

st.line_chart(yearly_bookings)
st.subheader("📊 Key Business Metrics")

col1, col2, col3, col4 = st.columns(4)
st.subheader("🏨 Bookings by Hotel Type")

hotel_bookings = df["hotel"].value_counts()

st.bar_chart(hotel_bookings)
with col1:
    st.metric("Total Bookings", f"{total_bookings:,}")

with col2:
    st.metric("Cancelled Bookings", f"{cancelled_bookings:,}")

with col3:
    st.metric("Cancellation Rate", f"{cancellation_rate:.2f}%")

with col4:
    st.metric("Average ADR", f"{average_adr:.2f}")
    st.subheader("❌ Booking Cancellation Analysis")

cancellation_data = filtered_df["is_canceled"].value_counts()

cancellation_data.index = cancellation_data.index.map({
    0: "Not Cancelled",
    1: "Cancelled"
})

st.bar_chart(cancellation_data)

st.subheader("💰 Average ADR by Hotel Type")

adr_by_hotel = filtered_df.groupby("hotel")["adr"].mean()

st.bar_chart(adr_by_hotel)

st.subheader("📊 Bookings by Market Segment")

market_segment_bookings = filtered_df["market_segment"].value_counts()

st.bar_chart(market_segment_bookings)

st.subheader("👥 Bookings by Customer Type")

customer_type_bookings = filtered_df["customer_type"].value_counts()

st.bar_chart(customer_type_bookings)

st.subheader("📅 Booking Lead Time Distribution")

st.line_chart(
filtered_df["lead_time"].value_counts().sort_index()
)

st.subheader("❌ Cancellation Rate by Hotel Type")
# ==============================
# REVENUE ANALYSIS
# ==============================

st.subheader("💰 Revenue Analysis")

# Revenue by Hotel Type
revenue_by_hotel = (
    filtered_df.groupby("hotel")["adr"]
    .mean()
    .reset_index()
)

revenue_by_hotel.columns = ["Hotel Type", "Average ADR"]

st.bar_chart(
    revenue_by_hotel.set_index("Hotel Type")
)

# Revenue by Customer Type
st.subheader("Average ADR by Customer Type")

revenue_by_customer = (
    filtered_df.groupby("customer_type")["adr"]
    .mean()
    .reset_index()
)

revenue_by_customer.columns = ["Customer Type", "Average ADR"]

st.bar_chart(
    revenue_by_customer.set_index("Customer Type")
)
cancellation_by_hotel = (
    filtered_df.groupby("hotel")["is_canceled"]
    .mean()
    .mul(100)
    .to_frame("Cancellation Rate (%)")
)

st.bar_chart(cancellation_by_hotel)
# Bookings by Hotel Type
st.subheader("🏨 Bookings by Hotel Type")

bookings_by_hotel = (
    filtered_df["hotel"]
    .value_counts()
    .rename_axis("Hotel Type")
    .reset_index(name="Bookings")
)

st.bar_chart(
    bookings_by_hotel.set_index("Hotel Type")
)
st.subheader("💵 Average ADR by Market Segment")
monthly_adr = (
    filtered_df.groupby(
        "arrival_date_month",
        observed=True
    )["adr"]
    .mean()
)

st.bar_chart(monthly_adr)

st.subheader("📅 Monthly Booking Trend")

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

filtered_df["arrival_date_month"] = pd.Categorical(
    filtered_df["arrival_date_month"],
    categories=month_order,
    ordered=True
)

monthly_bookings = (
    filtered_df.groupby(
        "arrival_date_month",
        observed=True
    ).size()
)

st.bar_chart(monthly_bookings)

# ==============================
# BUSINESS INSIGHTS
# ==============================

st.subheader("💡 Key Business Insights")

# Highest booking hotel
hotel_booking_counts = filtered_df["hotel"].value_counts()

if len(hotel_booking_counts) > 0:
    top_hotel = hotel_booking_counts.idxmax()
    top_hotel_bookings = hotel_booking_counts.max()

    st.write(
        f"🏨 **{top_hotel}** has the highest number of bookings "
        f"with **{top_hotel_bookings:,} bookings**."
    )

# Cancellation insight
if len(filtered_df) > 0:
    cancellation_rate_insight = (
        filtered_df["is_canceled"].mean() * 100
    )

    st.write(
        f"❌ The current cancellation rate is "
        f"**{cancellation_rate_insight:.2f}%**."
    )

# ADR insight
if len(filtered_df) > 0:
    current_adr = filtered_df["adr"].mean()

    st.write(
        f"💰 The average daily room rate (ADR) is "
        f"**{current_adr:.2f}**."
    )

# Lead time insight
if len(filtered_df) > 0:
    current_lead_time = filtered_df["lead_time"].mean()

    st.write(
        f"📅 The average booking lead time is "
        f"**{current_lead_time:.2f} days**."
    )
    # ==========================================
# 12. HOTEL PERFORMANCE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("HOTEL PERFORMANCE ANALYSIS")
print("=" * 50)

# Bookings by hotel
hotel_bookings = filtered_df["hotel"].value_counts()

print("\nBookings by Hotel:")
print(hotel_bookings)

# Cancellation rate by hotel
cancellation_by_hotel = (
    filtered_df.groupby("hotel")["is_canceled"]
    .mean() * 100
)

print("\nCancellation Rate by Hotel (%):")
print(cancellation_by_hotel.round(2))

# Average ADR by hotel
adr_by_hotel = (
    filtered_df.groupby("hotel")["adr"]
    .mean()
)

print("\nAverage ADR by Hotel:")
print(adr_by_hotel.round(2))
