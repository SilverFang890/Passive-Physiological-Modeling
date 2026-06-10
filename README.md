# PhysioCast: A Personal Physiological Forecasting Platform Using Passive Sensing Data

PhysioCast is a personal digital phenotyping and physiological modeling platform designed to understand, explain, and predict physiological recovery using passive sensing data.

The project uses wearable-derived physiological signals and behavioral context to identify factors that influence recovery and forecast future physiological state.

Rather than functioning as a health tracker, Human Dashboard aims to answer questions such as:

> Why did recovery improve or decline?

> Which behaviors most strongly influence physiological outcomes?

> Can future physiological state be predicted using passive sensing?

---

## Project Goals

### Primary Goals

- Build a passive physiological modeling system
- Forecast future physiological variables
- Understand drivers of recovery and physiological strain
- Develop a reusable health analytics platform
- Create a portfolio-quality health data science project

### Secondary Goals

- Estimate occupational workload
- Estimate work duration
- Estimate work intensity
- Explore personalized recovery modeling
- Build dashboard-based physiological insights

---

## Core Research Question

> Which behavioral, occupational, and environmental factors most strongly influence physiological recovery?

Secondary questions include:

- Can future recovery be predicted using passive sensing?
- Can future HRV be predicted?
- Can future resting heart rate be predicted?
- Can future sleep duration be predicted?
- Can work intensity be estimated passively?

---

## Design Philosophy

### Passive First

The system should continue collecting useful information even when the user provides no active input.

Preferred data sources:

- Wearables
- Location
- Calendars
- Environmental data

Avoid:

- Daily surveys
- Mood tracking
- Journaling
- Manual data entry

### Objective Outcomes

The project focuses on measurable physiological outcomes.

Examples:

- Heart Rate Variability (HRV)
- Resting Heart Rate (RHR)
- Sleep Duration
- Activity Load

The project intentionally avoids subjective targets such as:

- Happiness
- Motivation
- Mood

### Personal Modeling

This is a single-subject modeling project.

The goal is understanding one individual's physiology rather than building population-level models.

---

## Data Pipeline

The project follows a layered architecture:

```text
Raw Data
    ↓
Feature Engineering
    ↓
Modeling Dataset
    ↓
Prediction Models
    ↓
Dashboard & Insights
```

### Current MVP Pipeline

```text
Apple Health Export
    ↓
XML Parser
    ↓
Structured Tables
    ↓
Daily Feature Dataset
    ↓
Prediction Models
```

---

## Data Sources

### Current

#### Apple Health

Primary source of truth.

Signals currently used:

- Sleep
- HRV
- Resting Heart Rate
- Heart Rate
- Steps
- Active Energy Burned
- Workouts

### Future

Potential future integrations:

- Location
- Weather
- Calendar Events
- Work Schedules
- Nutrition
- Alcohol Consumption

---

## Repository Structure

```text
human-dashboard/
│
├── docs/
│   ├── proposal.md
│   ├── data_schema.md
│   ├── data_sources.md
│   ├── literature_review.md
│   ├── mvp_plan.md
│   ├── decisions.md
│   └── PROJECT_CONTEXT.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_audit.ipynb
│   └── ...
│
├── src/
│   ├── ingestion/
│   ├── features/
│   ├── models/
│   └── evaluation/
│
├── tests/
│
└── README.md
```

---

## Current Status

### Completed

- Apple Health export ingestion
- XML parser
- Structured parquet generation
- Sleep feature engineering
- Daily physiological dataset generation
- Automated dataset validation
- Initial exploratory analysis

### Current Dataset

One row per day containing:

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

Current MVP modeling window:

```text
2024-09-20 → Present
```

This period corresponds to consistent Apple Watch-derived physiological measurements.

---

## Initial Findings

Preliminary exploratory analysis shows:

| Relationship | Correlation |
|---|---:|
| Sleep ↔ HRV | +0.528 |
| Sleep ↔ Resting HR | -0.442 |
| HRV ↔ Resting HR | -0.653 |

Early evidence suggests:

- Sleep is strongly associated with physiological recovery.
- HRV and Resting HR capture complementary aspects of recovery.
- Step count alone is a poor proxy for physiological load.
- Workout duration alone is likely insufficient for workload estimation.

---

## Development Workflow

### Environment

Project uses:

```text
micromamba
```

Example activation:

```bash
micromamba activate passive-phys
```

### Testing

Run tests using:

```bash
python -m pytest
```

This ensures pytest uses the active environment.

---

## Roadmap

### Phase 1 — Data Ingestion ✅

- Apple Health export parsing
- Structured storage

### Phase 2 — Feature Engineering 🚧

- Sleep features
- Cardiovascular features
- Activity features
- Workload estimation

### Phase 3 — Exploratory Analysis

- Physiological relationships
- Recovery drivers
- Workload analysis

### Phase 4 — Forecasting

Targets:

- Next-day HRV
- Next-day Resting HR
- Next-night Sleep Duration

Candidate models:

- Linear Regression
- Random Forest
- XGBoost
- LightGBM

### Phase 5 — Dashboard

Potential components:

- Recovery trends
- Forecasts
- Behavioral explanations
- Personalized insights

---

## License

Personal research project.

License to be determined.