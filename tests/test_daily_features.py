from pathlib import Path

import pandas as pd


DATA_PATH = Path("data/processed/daily_features.parquet")


def test_daily_features_file_exists():
    assert DATA_PATH.exists()


def test_daily_features_has_required_columns():
    daily = pd.read_parquet(DATA_PATH)

    required_columns = {
        "date",
        "sleep_hours",
        "sleep_recorded",
        "very_low_sleep",
        "steps",
        "hrv_sdnn",
        "resting_hr",
        "workout_minutes",
    }

    assert required_columns.issubset(set(daily.columns))


def test_daily_features_has_unique_dates():
    daily = pd.read_parquet(DATA_PATH)

    assert daily["date"].is_unique


def test_daily_features_sorted_by_date():
    daily = pd.read_parquet(DATA_PATH)

    dates = pd.to_datetime(daily["date"])
    assert dates.is_monotonic_increasing


def test_daily_features_no_missing_core_activity_features():
    daily = pd.read_parquet(DATA_PATH)

    assert daily["steps"].isna().sum() == 0
    assert daily["workout_minutes"].isna().sum() == 0


def test_daily_features_sleep_flags_are_boolean():
    daily = pd.read_parquet(DATA_PATH)

    assert daily["sleep_recorded"].dropna().isin([True, False]).all()
    assert daily["very_low_sleep"].dropna().isin([True, False]).all()


def test_daily_features_values_are_reasonable():
    daily = pd.read_parquet(DATA_PATH)

    assert (daily["steps"] >= 0).all()
    assert (daily["workout_minutes"] >= 0).all()

    non_missing_sleep = daily["sleep_hours"].dropna()
    assert (non_missing_sleep >= 0).all()
    assert (non_missing_sleep <= 24).all()

    non_missing_hrv = daily["hrv_sdnn"].dropna()
    assert (non_missing_hrv > 0).all()

    non_missing_rhr = daily["resting_hr"].dropna()
    assert (non_missing_rhr > 0).all()