from pathlib import Path
import xml.etree.ElementTree as ET

import pandas as pd


RAW_PATH = Path("data/raw/apple_health/export.xml")
OUT_DIR = Path("data/processed")


QUANTITY_TYPES = {
    "HKQuantityTypeIdentifierHeartRate": "heart_rate",
    "HKQuantityTypeIdentifierRestingHeartRate": "resting_heart_rate",
    "HKQuantityTypeIdentifierHeartRateVariabilitySDNN": "hrv_sdnn",
    "HKQuantityTypeIdentifierStepCount": "steps",
    "HKQuantityTypeIdentifierActiveEnergyBurned": "active_energy",
}


CATEGORY_TYPES = {
    "HKCategoryTypeIdentifierSleepAnalysis": "sleep",
}


def parse_records(root):
    rows = []

    for record in root.findall("Record"):
        record_type = record.attrib.get("type")

        if record_type in QUANTITY_TYPES or record_type in CATEGORY_TYPES:
            rows.append(record.attrib)

    return pd.DataFrame(rows)


def parse_workouts(root):
    rows = []

    for workout in root.findall("Workout"):
        rows.append(workout.attrib)

    return pd.DataFrame(rows)


def clean_datetime_columns(df):
    for col in ["creationDate", "startDate", "endDate"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    return df


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Reading {RAW_PATH}")
    tree = ET.parse(RAW_PATH)
    root = tree.getroot()

    records = parse_records(root)
    workouts = parse_workouts(root)

    records = clean_datetime_columns(records)
    workouts = clean_datetime_columns(workouts)

    records["value_raw"] = records["value"]
    records["value_numeric"] = pd.to_numeric(
        records["value"],
        errors="coerce"
    )

    records.to_parquet(OUT_DIR / "apple_health_records.parquet", index=False)
    workouts.to_parquet(OUT_DIR / "workouts.parquet", index=False)

    print("Saved:")
    print(OUT_DIR / "apple_health_records.parquet")
    print(OUT_DIR / "workouts.parquet")
    print()
    print("Record counts:")
    print(records["type"].value_counts())
    print()
    print("Workout counts:")
    if len(workouts) > 0 and "workoutActivityType" in workouts.columns:
        print(workouts["workoutActivityType"].value_counts())
    else:
        print("No workouts found.")


if __name__ == "__main__":
    main()