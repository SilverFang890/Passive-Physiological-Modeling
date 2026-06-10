# Data Sources

## Overview

This project uses Apple Health exports as the primary data source. Raw records are extracted from `export.xml`, transformed into structured tables, and aggregated into daily physiological features.

---

## Raw Data Source

### Apple Health Export

Source:

```text
Health App → Profile → Export All Health Data
```

Primary file:

```text
data/raw/apple_health/export.xml
```

Processed outputs:

```text
data/processed/apple_health_records.parquet
data/processed/workouts.parquet
data/processed/daily_features_v1.parquet
```

---

## Modeling Window

The MVP dataset begins on:

```text
2024-09-20
```

This date corresponds to the start of consistent Apple Watch-derived physiological measurements.

Earlier phone-only records are excluded from MVP modeling.

---

## Physiological Signals

| Feature | Apple Health Type | Aggregation |
|----------|----------|----------|
| Steps | HKQuantityTypeIdentifierStepCount | Daily sum |
| Active Energy | HKQuantityTypeIdentifierActiveEnergyBurned | Daily sum |
| Heart Rate | HKQuantityTypeIdentifierHeartRate | Raw signal only |
| HRV SDNN | HKQuantityTypeIdentifierHeartRateVariabilitySDNN | Daily mean |
| Resting Heart Rate | HKQuantityTypeIdentifierRestingHeartRate | Daily mean |
| Workout Minutes | Workout.duration | Daily sum |
| Sleep Hours | Sleep stages | Daily sum |

---

## Sleep Processing

Sleep records originate from:

```text
HKCategoryTypeIdentifierSleepAnalysis
```

### Included Stages

```text
HKCategoryValueSleepAnalysisAsleepCore
HKCategoryValueSleepAnalysisAsleepREM
HKCategoryValueSleepAnalysisAsleepDeep
HKCategoryValueSleepAnalysisAsleepUnspecified
```

### Excluded Stages

```text
HKCategoryValueSleepAnalysisAwake
HKCategoryValueSleepAnalysisInBed
```

Sleep duration is computed as:

```text
(endDate - startDate)
```

Sleep is assigned to the wake date:

```python
sleep_date = endDate.date()
```

Daily sleep is calculated as the sum of all included sleep-stage durations associated with the wake date.

---

## Workout Processing

Workout records originate from:

```text
Workout
```

Current MVP feature:

```text
workout_minutes
```

Computed as:

```text
Daily sum of workout duration
```

### Current Workout Types Observed

| Workout Type | Count |
|---|---:|
| Traditional Strength Training | 41 |
| Running | 12 |
| Walking | 9 |
| Functional Strength Training | 1 |
| Stair Climbing | 1 |
| High Intensity Interval Training | 1 |
| Underwater Diving | 1 |

Future versions should incorporate workload estimation using duration and heart-rate-derived intensity.

---

## Daily Feature Table

Current daily feature set:

```text
date
sleep_hours
sleep_recorded
very_low_sleep
steps
hrv_sdnn
resting_hr
workout_minutes
```

Each row represents one calendar day within the MVP modeling window.

---

## Data Coverage

| Signal | First Date | Last Date | Unique Days |
|---|---|---|---:|
| Sleep Analysis | 2024-06-24 | 2026-06-09 | 634 |
| Active Energy Burned | 2022-10-25 | 2026-06-10 | 1320 |
| Heart Rate | 2024-09-20 | 2026-06-10 | 624 |
| HRV SDNN | 2024-09-20 | 2026-06-10 | 623 |
| Resting Heart Rate | 2024-09-20 | 2026-06-10 | 622 |
| Steps | 2019-11-27 | 2026-06-10 | 2373 |

---

## Data Quality Notes

### Missing Values

| Feature | Missing Days |
|---|---:|
| Steps | 0 |
| Workout Minutes | 0 |
| HRV SDNN | 6 |
| Resting Heart Rate | 7 |
| Sleep Hours | 84 |

### Sleep Characteristics

- Daily sleep table contains 629 days.
- Median sleep duration: 7.18 hours.
- Mean sleep duration: 6.88 hours.
- Very low sleep values are preserved because they may correspond to real academic, work, or stress-related sleep deprivation events.
- Long sleep durations are preserved because they may represent recovery sleep, illness, vacations, or naps.

---

## Known Limitations

1. Sleep data may include naps and fragmented sleep episodes.
2. Workout load currently uses duration only and does not account for intensity.
3. Missing HRV and resting heart rate values occur on a small number of days.
4. Location, weather, calendar events, nutrition, alcohol intake, and work-shift intensity are not yet incorporated.
5. Recovery score has not yet been formally defined.

---

## Next Planned Data Sources

| Source | Purpose |
|----------|----------|
| Location Data | Travel, routine disruption, commuting patterns |
| Weather Data | Environmental stress and exercise context |
| Calendar Events | Cognitive and scheduling load |
| Nutrition Logs | Energy balance and recovery |
| Alcohol Consumption | Recovery impairment and sleep disruption |
| Work Shift Features | Estimate occupational workload intensity |