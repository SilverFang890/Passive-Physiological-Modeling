from pathlib import Path
import pandas as pd

# import data
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "processed"

records = pd.read_parquet(DATA_DIR / "apple_health_records.parquet")
workouts = pd.read_parquet(DATA_DIR / "workouts.parquet")

# set datetime type
records["date"] = records["startDate"].dt.date
workouts["date"] = workouts["startDate"].dt.date

# set modeling window "watch era"
START_DATE = "2024-09-20"
records_mvp = records[records["date"] >= pd.to_datetime(START_DATE).date()].copy()
workouts_mvp = workouts[workouts["date"] >= pd.to_datetime(START_DATE).date()].copy()

# set duration to numeric type
workouts_mvp["duration"] = pd.to_numeric(
    workouts_mvp["duration"],
    errors="coerce"
)


# inital daily features
steps = (
    records_mvp[records_mvp["type"] == "HKQuantityTypeIdentifierStepCount"]
    .groupby("date")["value_numeric"]
    .sum()
    .rename("steps")
)
hrv = (
    records_mvp[records_mvp["type"] == "HKQuantityTypeIdentifierHeartRateVariabilitySDNN"]
    .groupby("date")["value_numeric"]
    .mean()
    .rename("hrv_sdnn")
)
resting_hr = (
    records_mvp[records_mvp["type"] == "HKQuantityTypeIdentifierRestingHeartRate"]
    .groupby("date")["value_numeric"]
    .mean()
    .rename("resting_hr")
)
workout_minutes = (
    workouts_mvp.groupby("date")["duration"]
    .sum()
    .rename("workout_minutes")
)

# create daily dataset
daily = pd.concat([steps, hrv, resting_hr, workout_minutes], axis=1).reset_index()
daily = daily.sort_values("date")
daily["workout_minutes"] = daily["workout_minutes"].fillna(0)


# sleep features
sleep = records_mvp[
    records_mvp["type"] == "HKCategoryTypeIdentifierSleepAnalysis"
].copy()
sleep["sleep_date"] = sleep["endDate"].dt.date

ASLEEP_VALUES = [
    "HKCategoryValueSleepAnalysisAsleepCore",
    "HKCategoryValueSleepAnalysisAsleepREM",
    "HKCategoryValueSleepAnalysisAsleepDeep",
    "HKCategoryValueSleepAnalysisAsleepUnspecified",
]

sleep_asleep = sleep[sleep["value_raw"].isin(ASLEEP_VALUES)].copy()
sleep_asleep["duration_hours"] = (
    sleep_asleep["endDate"] - sleep_asleep["startDate"]
).dt.total_seconds() / 3600

daily_sleep = (
    sleep_asleep
    .groupby("sleep_date")["duration_hours"]
    .sum()
    .rename("sleep_hours")
    .reset_index()
    .rename(columns={"sleep_date": "date"})
)

# calendar
date_index = pd.date_range(
    start=records_mvp["startDate"].dt.date.min(),
    end=records_mvp["startDate"].dt.date.max(),
    freq="D"
)
calendar = pd.DataFrame({
    "date": date_index.date
})

# full daily sleep on calendar
daily_sleep = calendar.merge(
    daily_sleep,
    on="date",
    how="left"
)

# create sleep flags
daily_sleep["sleep_recorded"] = (
    daily_sleep["sleep_hours"].notna()
)
daily_sleep["very_low_sleep"] = (
    daily_sleep["sleep_hours"] < 3
)

# merge all daily features
daily = daily.merge(
    daily_sleep,
    on="date",
    how="left"
)

# export
daily.to_parquet(
    DATA_DIR / "daily_features.parquet",
    index=False
)