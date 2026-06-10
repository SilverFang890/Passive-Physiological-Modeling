# PROJECT_CONTEXT.md
# Human Dashboard

Last Updated: 2026-06-10

---

# Project Overview

Human Dashboard is a personal digital phenotyping platform designed to model physiological recovery using passive sensing data.

The project integrates wearable-derived physiological signals with behavioral and environmental context to understand and predict recovery-related outcomes.

The primary objective is to identify factors that influence recovery and forecast future physiological state.

This project originated from the observation that wearable devices generate large amounts of physiological data but provide limited explanation for why physiological metrics change over time.

Rather than functioning as a health tracker, Human Dashboard aims to function as a physiological modeling and explanation system.

---

# Core Research Question

The central question of the project is:

> Which behavioral, occupational, and environmental factors most strongly influence physiological recovery?

Secondary questions include:

1. Can future recovery be predicted using passive sensing?
2. Can work duration be estimated using passive sensing?
3. Can work intensity be estimated using passive sensing?
4. Which variables consistently improve or degrade recovery?

---

# Design Philosophy

The project follows several core principles.

## Passive First

The system should continue collecting useful data even if the user does nothing.

Preferred data sources:

- Wearables
- Calendars
- Location
- Environmental data

Avoid:

- Daily surveys
- Journaling
- Manual calorie logging
- Manual mood reporting

---

## Objective Outcomes

The project focuses on measurable physiological outcomes.

Avoid subjective targets whenever possible.

Examples:

Good:
- HRV
- Resting HR
- Sleep duration

Avoid:
- Happiness
- Mood
- Motivation

These require subjective ground truth.

---

## Personal Modeling

This is a single-subject modeling project.

The goal is not population-level generalization.

The goal is understanding one individual's physiology.

The primary user is currently Samuel Eun.

---

## Preserve Raw Data

Raw source data should never be discarded.

All pipelines should follow:

Raw Data
→ Features
→ Modeling Dataset
→ Predictions

---

# Current Project Scope

## Included

- Apple Health ingestion
- Sleep analysis
- HRV analysis
- Resting HR analysis
- Activity analysis
- Workout analysis
- Daily feature generation
- Physiological forecasting
- Dashboard visualization

## Deferred

- Location modeling
- Calendar integration
- Weather integration
- Work duration estimation
- Work intensity estimation
- Recovery score generation

## Rejected

- Mood prediction
- Daily surveys
- Manual nutrition tracking

---

# Primary Targets

The project currently predicts raw physiological variables.

## Target 1

Next-day HRV

Purpose:

Primary recovery indicator.

---

## Target 2

Next-day resting heart rate

Purpose:

Physiological strain indicator.

---

## Target 3

Next-night sleep duration

Purpose:

Recovery behavior indicator.

---

# Why Recovery Scores Are Deferred

The project intentionally avoids creating a recovery score during MVP development.

Reason:

Recovery scores require subjective weighting decisions.

Instead:

1. Collect raw physiological variables.
2. Analyze relationships.
3. Create recovery score later if justified.

---

# Data Sources

## Apple Health

Current primary source of truth.

Variables include:

Sleep:
- Duration
- Timing
- Stages

Cardiovascular:
- HRV
- Resting HR
- Walking HR

Activity:
- Steps
- Active calories
- Exercise minutes
- Standing hours

Workouts:
- Type
- Duration
- Calories

Reliability:

High.

---

## Calendar

Status:

Deferred.

Future use:

- Work schedules
- Classes
- Social events

Reliability:

Moderate.

Represents planned rather than actual behavior.

---

## Weather

Status:

Deferred.

Future use:

- Temperature
- Humidity
- Daylight duration

Reliability:

High.

---

## Location

Status:

Deferred.

Future use:

- Work detection
- Commute estimation
- Context awareness

Reliability:

High.

---

# Data Architecture

The project uses four conceptual layers.

## Layer 1

Raw Events

Examples:

- Sleep sessions
- Heart rate records
- HRV measurements
- Workouts

Purpose:

Preserve source information.

---

## Layer 2

Feature Tables

Examples:

- Daily sleep metrics
- Daily cardiovascular metrics
- Daily activity metrics

Purpose:

Transform raw observations into meaningful features.

---

## Layer 3

Modeling Dataset

One row equals one day.

Contains:

- Features
- Targets

Purpose:

Machine learning.

---

## Layer 4

Predictions

Examples:

- Predicted HRV
- Predicted resting HR
- Predicted sleep duration

Purpose:

Forecasting and explanation.

---

# Current MVP

The MVP focuses exclusively on Apple Health.

Pipeline:

Apple Health Export
→ XML Parser
→ Raw Tables
→ Daily Features
→ Modeling Dataset
→ Prediction Models
→ Dashboard

No additional data sources are required for MVP completion.

---

# Current Repository Structure

```text
human-dashboard/
│
├── docs/
│   ├── proposal.md
│   ├── data_schema.md
│   ├── mvp_plan.md
│   ├── literature_review.md
│   └── decisions.md
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── exports/
│
├── src/
│   ├── ingestion/
│   ├── features/
│   ├── models/
│   ├── dashboard/
│   └── utils/
│
├── notebooks/
│
├── tests/
│
└── README.md
```

---

# Technical Roadmap

## Phase 1

Apple Health ingestion.

Deliverables:

- XML parser
- Raw tables

Status:

Next task.

---

## Phase 2

Feature generation.

Deliverables:

- Daily sleep features
- Daily cardiovascular features
- Daily activity features

---

## Phase 3

Exploratory analysis.

Questions:

- How does sleep affect HRV?
- How does activity affect HRV?
- How does exercise affect resting HR?

---

## Phase 4

Prediction models.

Targets:

- HRV
- Resting HR
- Sleep duration

Candidate models:

- Linear Regression
- Random Forest
- XGBoost

---

## Phase 5

Dashboard.

Pages:

- Overview
- Trends
- Predictions

---

# Open Research Questions

## OQ001

How should work duration be estimated?

Potential future inputs:

- Calendar
- Location
- Activity
- Heart rate

---

## OQ002

How should work intensity be estimated?

Potential future inputs:

- Steps
- Active calories
- Heart rate
- Standing time

---

## OQ003

How should recovery be summarized?

Current answer:

Unknown.

Recovery score deferred.

---

## OQ004

Which prediction horizon is most useful?

Potential options:

- 24 hours
- 48 hours
- 72 hours

---

# Important Decisions

1. Apple Health is the primary source of truth.
2. Strava is not required.
3. Mood prediction is excluded.
4. Recovery score is deferred.
5. One row equals one day.
6. Personalized models are preferred.
7. Raw data is always preserved.
8. MVP focuses on physiology before context.
9. Work estimation is a future phase.
10. Passive sensing is a hard requirement.


---

# Project Update — 2026-06-10

## Pipeline Progress

Phase 1 (Apple Health ingestion) is complete.

The project has successfully progressed from:

```text
Apple Health Export
→ XML Parser
→ Structured Tables
→ Daily Physiological Dataset
```

The current implementation includes:

```text
src/ingestion/parse_apple_health.py
src/features/build_daily_features.py
```

---

## Apple Health Data Successfully Parsed

### Raw Outputs

Generated files:

```text
data/processed/apple_health_records.parquet
data/processed/workouts.parquet
```

Parser stores:

```text
value_raw
value_numeric
```

Reason:

- Sleep records require categorical values.
- Physiological measurements require numeric values.

---

## Apple Health Coverage

| Signal | First Date | Last Date | Unique Days |
|---|---|---|---:|
| Sleep Analysis | 2024-06-24 | 2026-06-09 | 634 |
| Active Energy Burned | 2022-10-25 | 2026-06-10 | 1320 |
| Heart Rate | 2024-09-20 | 2026-06-10 | 624 |
| HRV SDNN | 2024-09-20 | 2026-06-10 | 623 |
| Resting Heart Rate | 2024-09-20 | 2026-06-10 | 622 |
| Steps | 2019-11-27 | 2026-06-10 | 2373 |

---

## MVP Modeling Window

The MVP dataset begins on:

```text
2024-09-20
```

Reason:

This is the first date with consistent Apple Watch-derived physiological measurements.

Development should use:

```python
records_mvp
workouts_mvp
```

rather than the full historical export.

Earlier phone-only data is excluded from MVP modeling.

---

## Sleep Processing Decisions

Sleep source:

```text
HKCategoryTypeIdentifierSleepAnalysis
```

Included stages:

```text
HKCategoryValueSleepAnalysisAsleepCore
HKCategoryValueSleepAnalysisAsleepREM
HKCategoryValueSleepAnalysisAsleepDeep
HKCategoryValueSleepAnalysisAsleepUnspecified
```

Excluded stages:

```text
HKCategoryValueSleepAnalysisAwake
HKCategoryValueSleepAnalysisInBed
```

Sleep duration is calculated as:

```text
endDate - startDate
```

Sleep is assigned to:

```python
sleep_date = endDate.date()
```

This assigns sleep to the day the user wakes up.

Sleep table contains:

```text
629 days
```

Summary:

| Metric | Value |
|---|---:|
| Mean Sleep | 6.88 h |
| Median Sleep | 7.18 h |
| Maximum Sleep | 14.14 h |
| Minimum Sleep | 0.25 h |

Important decision:

Extremely low sleep observations are preserved.

Reason:

The user has experienced genuine periods of severe sleep restriction during finals and other high-stress periods. Rare physiological states are considered valuable signal rather than noise.

---

## Daily Feature Dataset

Generated by:

```text
src/features/build_daily_features.py
```

Output:

```text
data/processed/daily_features.parquet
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

One row represents one day.

---

## Current Data Quality

Missing values:

| Feature | Missing Days |
|---|---:|
| Steps | 0 |
| Workout Minutes | 0 |
| HRV SDNN | 6 |
| Resting Heart Rate | 7 |
| Sleep Hours | 84 |

Dataset quality is considered high.

---

## Initial Physiological Findings

Correlation analysis:

| Relationship | Correlation |
|---|---:|
| Sleep ↔ HRV | +0.528 |
| Sleep ↔ Resting HR | -0.442 |
| HRV ↔ Resting HR | -0.653 |
| Steps ↔ HRV | +0.013 |
| Steps ↔ Resting HR | -0.060 |
| Workout Minutes ↔ HRV | +0.045 |
| Workout Minutes ↔ Resting HR | -0.129 |

Interpretation:

- Sleep, HRV, and resting HR show strong recovery-related relationships.
- Step count appears to be a poor proxy for physiological load.
- Workout duration alone is likely insufficient.
- Future workload estimation should incorporate exercise intensity rather than duration alone.

---

## Testing

Current automated tests:

```text
tests/test_daily_features.py
```

Run using:

```bash
python -m pytest
```

Important note:

Use `python -m pytest` rather than `pytest` because Homebrew pytest may override the micromamba environment pytest executable.

---

## Current Project State

Completed:

- Apple Health export ingestion
- XML parsing
- Structured parquet generation
- Sleep feature engineering
- Daily physiological dataset generation
- Initial exploratory analysis
- Automated dataset validation

Current focus:

- Recovery target exploration
- Physiological forecasting targets
- Workload estimation design

Next notebook:

```text
notebooks/02_recovery_target.ipynb
```

Important note:

The official project position remains that recovery score generation is deferred until sufficient exploratory analysis has been completed. Current primary targets remain:

- Next-day HRV
- Next-day Resting Heart Rate
- Next-night Sleep Duration