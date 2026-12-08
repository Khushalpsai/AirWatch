import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "data" / "raw" / "delhi_pm25_daily_2024.csv"
OUTPUT_DIR = ROOT / "data" / "processed"
REPORT_DIR = ROOT / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok = True)
REPORT_DIR.mkdir(parents= True, exist_ok = True)

#loading the data

df = pd.read_csv(INPUT_FILE)

df["period_start"] = pd.to_datetime(df["period_start"])

for col in ["mean","min","max","n"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["partial_day"] = df["n"] < 24

df["high_value_review"] = df["mean"] >= 1000

df["quality_status"] = "Normal"

df.loc[df["partial_day"], "quality_status"] = "Partial measurements"

df.loc[
    df["high_value_review"],
    "quality_status"
] = "High value - review required"


print("QUALITY REPORT !!")
print("Total Records:", len(df))
print("Partial measurement record: ", df["partial_day"].sum())
print("High-value records requiring review:", df["high_value_review"].sum())

print("\nQuality status distribution")
print(df["quality_status"].value_counts())

quality_file = OUTPUT_DIR / "delhi_pm25_quality_checked.csv"
df.to_csv(quality_file, index=False)

#calculating all the required stuff of daily staation-level averages
df.to_csv(quality_file, index=False)

