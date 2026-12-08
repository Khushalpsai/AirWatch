import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data/raw/delhi_pm25_daily_2024.csv")

df["period_start"] = pd.to_datetime(df["period_start"])

for col in ["mean","min","max","n"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")


print("\n========== HISTORICAL ANALYSIS ========")
#total record
print("\nTotal record: ", len(df))
print("\nStations: ", df["station_id"].nunique())
print("Start date:", df["period_start"].min())
print("End date:", df["period_start"].max())


duplicates = df.duplicated(
    subset=["station_id", "period_start"]
).sum()

print("\nDuplicate station-day records:", duplicates)

station_counts = (
    df.groupby("station_id")
    .size()
    .sort_values(ascending=False)
)

print("\nRecords per station:")
print(station_counts)

# 4. Number of measurements per day
print("\nUnderlying measurements per daily record:")
print(df["n"].describe())

print("\nRecords with fewer than 24 measurements:")
print((df["n"] < 24).sum())

# 5. Check extreme values
print("\nRecords with mean >= 1000:")
print(df[df["mean"] >= 1000])

# 6. Daily city-level trend
# Equal weight to each station's daily mean
daily_city = (
    df.groupby("period_start")
    .agg(
        city_mean=("mean", "mean"),
        stations_reporting=("station_id", "nunique")
    )
    .reset_index()
)

print("\nDaily city-level summary:")
print(daily_city.head(10))

# 7. Plot historical trend
plt.figure(figsize=(14, 6))

plt.plot(
    daily_city["period_start"],
    daily_city["city_mean"],
    label="Daily average across stations",
    linewidth=1
)

plt.plot(
    daily_city["period_start"],
    daily_city["city_mean"].rolling(7).mean(),
    label="7-day rolling average",
    linewidth=2
)

plt.title("Delhi PM2.5 - Historical Trend (2024)")
plt.xlabel("Date")
plt.ylabel("PM2.5 (µg/m³)")

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "reports/delhi_pm25_trend_2024.png",
    dpi=200
)

plt.show()

print("\nGraph saved successfully!")