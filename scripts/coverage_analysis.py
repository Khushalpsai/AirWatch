import pandas as pd

df = pd.read_csv("data/raw/air_quality_sample.csv")

target_cities = [
    "Delhi", "Chandigarh", "Jaipur", "Lucknow",
    "Mumbai", "Pune", "Ahmedabad", "Bengaluru",
    "Chennai", "Hyderabad", "Amaravati",
    "Kolkata", "Patna", "Bhopal", "Guwahati"
]

selected = df[df["city"].isin(target_cities)].copy()

coverage = selected.groupby("city").agg(
    total_stations=("station", "nunique"),
    latitude=("latitude", "mean"),
    longitude=("longitude", "mean"),
    latest_update=("last_update", "max")
)

pollutant_coverage = selected.pivot_table(
    index="city",
    columns="pollutant_id",
    values="pollutant_avg",
    aggfunc="count"
)

coverage = coverage.join(pollutant_coverage)
coverage = coverage.reindex(target_cities)

coverage["total_stations"] = (
    coverage["total_stations"].fillna(0).astype(int)
)

coverage["status"] = coverage["total_stations"].apply(
    lambda x: "Available" if x > 0 else "Unavailable"
)

# Export
coverage.to_csv("reports/city_coverage.csv")

print("\n========== CITY COVERAGE REPORT ==========")
print(coverage.to_string())

print("\nReport saved successfully")
