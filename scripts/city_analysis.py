import pandas as pd

df = pd.read_csv("data/raw/air_quality_sample.csv")

#total stations per city
city_stations = (
    df.groupby("city")["station"]
    .nunique()
    .sort_values(ascending=False)
)


print("\nTop 15 cities by number of stations")
print(city_stations.head(15))

#pollutant which are there
pollutant_count = df.groupby("pollutant_id").agg(
    total_records = ("pollutant_id","count"),
    available_values = ("pollutant_avg","count"),
    missing_values = ("pollutant_avg", lambda x: x.isna().sum())
)

print(pollutant_count)

#city_wise pollutant recording
city_pollution = df.pivot_table(
    index = "city",
    columns="pollutant_id",
    values = "pollutant_avg",
    aggfunc="mean"
)

print(city_pollution.head(15))

# Save results
city_stations.to_csv(
    "reports/city_station_counts.csv"
)

pollutant_count.to_csv(
    "reports/pollutant_analysis.csv"
)

city_pollution.to_csv(
    "reports/city_pollution_summary.csv"
)

print("\nAnalysis completed!")