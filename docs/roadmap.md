# PhysioCast Roadmap

## Vision

PhysioCast aims to build a personalized physiological forecasting system that explains and predicts changes in physiological state using passive sensing data.

The long-term goal is to develop a personal physiological digital twin capable of forecasting recovery, identifying behavioral drivers, and providing personalized physiological insights.

---

# Phase 0 — Foundation ✅ Complete

## Objective

Establish project infrastructure and ingest Apple Health data.

## Deliverables

- Repository structure
- Micromamba environment
- Documentation
- Testing framework
- Apple Health export ingestion
- XML parser

## Outputs

```text
apple_health_records.parquet
workouts.parquet
```

---

# Phase 1 — Daily Physiological Dataset ✅ Complete

## Objective

Transform raw Apple Health records into a modeling-ready daily dataset.

## Deliverables

- Sleep processing
- HRV processing
- Resting HR processing
- Activity aggregation
- Workout aggregation
- Daily feature generation
- Missing data validation

## Outputs

```text
daily_features_v1.parquet
```

Current features:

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

## Key Finding

Sleep, HRV, and resting heart rate already exhibit meaningful physiological relationships.

---

# Phase 2 — Physiological State Exploration 🚧 Current

## Objective

Determine the most scientifically defensible target variable.

## Questions

### Option A

Predict raw physiological variables.

Targets:

- Next-day HRV
- Next-day Resting HR
- Next-night Sleep Duration

### Option B

Construct a latent recovery score.

Potential inputs:

- Sleep
- HRV
- Resting HR

## Deliverables

```text
notebooks/02_recovery_target.ipynb
```

## Success Criteria

Clearly justify what PhysioCast should predict.

---

# Phase 3 — Physical Load Estimation

## Objective

Develop physiologically meaningful measures of physical stress.

The current feature:

```text
workout_minutes
```

is too simplistic and does not adequately represent physiological load.

## Layer 1 — Training Load

Intentional exercise only.

Examples:

- Strength training
- Running
- HIIT
- Sports

Potential inputs:

- Workout duration
- Workout heart rate
- Workout calories
- Workout type

Potential features:

```text
workout_load
weekly_training_load
acute_training_load
chronic_training_load
training_monotony
training_strain
```

Goal:

Determine whether exercise load predicts future physiological state better than workout duration alone.

---

## Layer 2 — Daily Physical Load

All physical exertion experienced by the body.

Examples:

- Exercise
- Restaurant shifts
- Campus walking
- Travel days
- Manual labor

Potential inputs:

- Steps
- Active Energy
- Heart Rate
- Workout Data

Potential features:

```text
daily_physical_load
daily_energy_expenditure
physical_load_7d_avg
physical_load_delta
```

Goal:

Measure total daily physical stress regardless of source.

Important hypothesis:

For this project, daily physical load may be more predictive than workout load because occupational activity can exceed formal exercise volume.

## Success Criteria

Physical load features outperform workout duration in physiological forecasting tasks.

---

# Phase 4 — Forecasting Baselines

## Objective

Determine whether future physiological state can be predicted.

## Targets

- Next-day HRV
- Next-day Resting HR
- Next-night Sleep Duration

## Models

### Baseline

```text
Previous day's value
```

### Baseline

```text
7-day moving average
```

### Machine Learning

- Linear Regression
- Random Forest
- XGBoost
- LightGBM

## Deliverables

```text
baseline_results.md
```

## Success Criteria

Models outperform naive baselines.

---

# Phase 5 — Data Sync & Pipeline Automation

## Objective

Automate data updates and prediction generation.

## Initial Version

```text
New Apple Health Export
→ Rebuild Daily Dataset
→ Rebuild Features
→ Refresh Predictions
```

## Future Version

```text
Automatic Export
→ Scheduled Sync
→ Automated Pipeline
```

## Deliverables

- Automated ingestion pipeline
- Automated feature generation
- Automated model refresh

---

# Phase 6 — Explainability

## Objective

Understand why physiological changes occur.

## Questions

- Which features drive HRV?
- Which features drive Resting HR?
- Which features drive Sleep?
- Which features drive Recovery?

## Methods

- SHAP
- Feature importance
- Partial dependence analysis

## Outputs

```text
Top Recovery Drivers
Top HRV Drivers
Top Sleep Drivers
```

---

# Phase 7A — Behavioral Context

## Objective

Incorporate behavioral signals that may explain physiological changes.

### Location

Potential features:

```text
home_time
work_time
gym_time
travel_days
commute_distance
```

### Spending Data

Spending data should be treated as behavioral context rather than financial information.

Potential features:

```text
daily_total_spend
daily_restaurant_spend
daily_coffee_spend
daily_alcohol_spend
late_night_purchase_count
weekend_spend
```

Example mappings:

```text
Restaurant purchases → eating behavior
Alcohol purchases → recovery disruption
Coffee purchases → stimulant use
```

### Work Schedule

Potential features:

```text
shift_count
shift_duration
consecutive_work_days
days_since_last_day_off
```

## Goal

Determine whether behavioral context improves physiological forecasts.

---

# Phase 7B — Environmental Context

## Objective

Incorporate environmental factors.

### Weather

Potential features:

```text
temperature
humidity
rainfall
daylight_duration
```

### Calendar

Potential features:

```text
class_load
meeting_count
social_events
```

## Goal

Determine whether environmental context improves physiological forecasts.

---

# Phase 8 — Occupational Load Modeling

## Objective

Estimate occupational workload using passive sensing.

This phase is one of the primary long-term research goals of PhysioCast.

### Work Duration Estimation

Potential inputs:

- Location
- Calendar
- Steps
- Heart Rate

Potential outputs:

```text
work_start_time
work_end_time
shift_duration
```

### Work Intensity Estimation

Potential inputs:

- Heart Rate
- Active Energy
- Steps
- Shift Duration
- Physical Load Features

Potential outputs:

```text
shift_load
occupational_load
weekly_workload
```

### Total Recovery Load

Long-term objective:

Estimate the total physiological burden experienced by the user.

Components:

```text
Training Load
+
Daily Physical Load
+
Occupational Load
+
Behavioral Load
+
Environmental Load
```

This becomes the foundation for future recovery modeling.

---

# Phase 9 — Dashboard

## Objective

Create a user-facing interface for exploration and forecasting.

### Overview

Current physiological state.

### Forecast

Future physiological predictions.

### Drivers

Behavioral explanations.

### Trends

Historical physiological trends.

### Load

Training load, physical load, and occupational load tracking.

---

# Phase 10 — Personal Physiological Digital Twin

## Objective

Develop a personalized physiological simulation system.

## Inputs

- Sleep
- HRV
- Resting HR
- Activity
- Training Load
- Physical Load
- Occupational Load
- Location
- Weather
- Calendar
- Spending Behavior

## Outputs

- Recovery forecasts
- Physiological state forecasts
- Behavioral recommendations
- Driver analysis

## Long-Term Vision

A personalized digital twin capable of explaining and forecasting physiological outcomes using passive sensing data.

---

# Immediate Next Steps

1. Build `02_recovery_target.ipynb`
2. Create training load features
3. Create daily physical load features
4. Train first forecasting baseline for HRV
5. Compare forecasting raw physiology versus recovery score targets
6. Select official MVP prediction targets

The project transitions from data engineering to physiological modeling once forecasting baselines are established.