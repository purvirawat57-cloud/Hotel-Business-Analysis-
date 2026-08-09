import pandas as pd

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("hotel_bookings_data.csv")

print("=" * 50)
print("HOTEL BUSINESS ANALYSIS - EDA")
print("=" * 50)

print("\nDataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nBasic Statistics:")
print(df.describe())

# ==========================================
# 2. DATA CLEANING
# ==========================================

print("\n" + "=" * 50)
print("DATA CLEANING")
print("=" * 50)

# Create cleaned copy
cleaned_df = df.copy()

# Fill missing values
if "children" in cleaned_df.columns:
    cleaned_df["children"] = cleaned_df["children"].fillna(0)

if "city" in cleaned_df.columns:
    cleaned_df["city"] = cleaned_df["city"].fillna("Unknown")

if "agent" in cleaned_df.columns:
    cleaned_df["agent"] = cleaned_df["agent"].fillna(0)

if "company" in cleaned_df.columns:
    cleaned_df["company"] = cleaned_df["company"].fillna(0)

# Remove duplicates
before_duplicates = len(cleaned_df)

cleaned_df = cleaned_df.drop_duplicates()

after_duplicates = len(cleaned_df)

print("\nDuplicate rows removed:",
      before_duplicates - after_duplicates)

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

# Save cleaned dataset
cleaned_df.to_csv(
    "hotel_bookings_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
print("Final shape:", cleaned_df.shape)

# ==========================================
# 3. KEY BUSINESS KPIs
# ==========================================

print("\n" + "=" * 50)
print("KEY BUSINESS KPIs")
print("=" * 50)

total_bookings = len(cleaned_df)

cancelled_bookings = int(
    cleaned_df["is_canceled"].sum()
)

cancellation_rate = (
    cancelled_bookings / total_bookings * 100
)

average_adr = cleaned_df["adr"].mean()

total_adults = cleaned_df["adults"].sum()
total_children = cleaned_df["children"].sum()
total_babies = cleaned_df["babies"].sum()

total_weekend_nights = (
    cleaned_df["stays_in_weekend_nights"].sum()
)

total_week_nights = (
    cleaned_df["stays_in_weekdays_nights"].sum()
)

average_lead_time = cleaned_df["lead_time"].mean()

print("\nTotal Bookings:", total_bookings)
print("Cancelled Bookings:", cancelled_bookings)
print("Cancellation Rate:",
      round(cancellation_rate, 2), "%")
print("Average ADR:", round(average_adr, 2))
print("Total Adults:", total_adults)
print("Total Children:", total_children)
print("Total Babies:", total_babies)
print("Weekend Nights:", total_weekend_nights)
print("Week Nights:", total_week_nights)
print("Average Lead Time:",
      round(average_lead_time, 2), "days")

# ==========================================
# 4. HOTEL PERFORMANCE
# ==========================================

print("\n" + "=" * 50)
print("HOTEL PERFORMANCE ANALYSIS")
print("=" * 50)
print("\nColumns available after cleaning:")
print(cleaned_df.columns.tolist())
hotel_bookings = cleaned_df["hotel"].value_counts()

print("\nBookings by Hotel:")
print(hotel_bookings)

cancellation_by_hotel = (
    cleaned_df.groupby("hotel")["is_canceled"]
    .mean() * 100
)

print("\nCancellation Rate by Hotel (%):")
print(cancellation_by_hotel.round(2))

adr_by_hotel = (
    cleaned_df.groupby("hotel")["adr"]
    .mean()
)

print("\nAverage ADR by Hotel:")
print(adr_by_hotel.round(2))

# ==========================================
# 5. CUSTOMER ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("CUSTOMER ANALYSIS")
print("=" * 50)

customer_bookings = (
    cleaned_df["customer_type"].value_counts()
)

print("\nBookings by Customer Type:")
print(customer_bookings)

market_bookings = (
    cleaned_df["market_segment"].value_counts()
)

print("\nBookings by Market Segment:")
print(market_bookings)

# ==========================================
# 6. MONTHLY ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY BOOKING ANALYSIS")
print("=" * 50)

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

cleaned_df["arrival_date_month"] = pd.Categorical(
    cleaned_df["arrival_date_month"],
    categories=month_order,
    ordered=True
)

monthly_bookings = (
    cleaned_df
    .groupby(
        "arrival_date_month",
        observed=True
    )
    .size()
)

print("\nBookings by Month:")
print(monthly_bookings)

# ==========================================
# 7. LEAD TIME ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("LEAD TIME ANALYSIS")
print("=" * 50)

print(
    "\nAverage Booking Lead Time:",
    round(average_lead_time, 2),
    "days"
)

cleaned_df["lead_time_group"] = pd.cut(
    cleaned_df["lead_time"],
    bins=[-1, 30, 90, 180, float("inf")],
    labels=[
        "0-30 days",
        "31-90 days",
        "91-180 days",
        "180+ days"
    ]
)

lead_time_cancellation = (
    cleaned_df
    .groupby(
        "lead_time_group",
        observed=True
    )["is_canceled"]
    .mean() * 100
)

print("\nCancellation Rate by Lead Time Group (%):")
print(lead_time_cancellation.round(2))

# ==========================================
# FINAL MESSAGE
# ==========================================

print("\n" + "=" * 50)
print("FINAL EDA COMPLETED SUCCESSFULLY!")
print("=" * 50)