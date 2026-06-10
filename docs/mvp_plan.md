# MVP Plan
## Human Dashboard

---

# Objective

Build the smallest possible version of Human Dashboard capable of:

1. Ingesting Apple Health data
2. Creating a daily physiological feature table
3. Visualizing physiological trends
4. Predicting future physiological outcomes

The MVP is intended to validate the project's core assumptions before introducing additional data sources such as calendar, weather, or location.

---

# MVP Success Criteria

The MVP is successful if it can answer:

> Given today's physiological state and behavior, can we predict tomorrow's physiological recovery?

Specifically:

- Import Apple Health data
- Generate daily physiological features
- Train a baseline predictive model
- Display results in an interactive dashboard

---

# Scope

## Included

| Component | Included |
|------------|------------|
| Apple Health ingestion | Yes |
| Sleep analysis | Yes |
| HRV analysis | Yes |
| Resting heart rate analysis | Yes |
| Activity analysis | Yes |
| Workout analysis | Yes |
| Daily feature table | Yes |
| Baseline prediction model | Yes |
| Dashboard | Yes |

## Excluded

| Component | Reason |
|------------|------------|
| Calendar integration | Phase 2 |
| Weather integration | Phase 2 |
| Location tracking | Phase 2 |
| Work estimation | Phase 2 |
| Work intensity modeling | Phase 3 |
| Recovery score | Future research |
| Explainability layer | Future phase |
| Automated cloud deployment | Future phase |

---

# MVP Architecture

```text
Apple Health Export
        ↓
XML Parser
        ↓
Raw Tables
        ↓
Feature Engineering
        ↓
Daily Modeling Dataset
        ↓
Prediction Model
        ↓
Dashboard
```

---

# Data Sources

## Apple Health

### Required Metrics

| Domain | Variables |
|----------|----------|
| Sleep | Duration, start time, end time |
| Cardiovascular | HRV, resting HR |
| Activity | Steps, active calories |
| Exercise | Exercise minutes |
| Workouts | Type, duration |

---

# Deliverable 1

## Apple Health Ingestion

### Goal

Import Apple Health export files and load them into structured tables.

### Success Criteria

- Parse XML successfully
- Store raw sleep data
- Store raw HRV data
- Store raw heart rate data
- Store raw activity data
- Store workout data

### Output

```text
raw_sleep_events
raw_hrv_events
raw_heart_rate_events
raw_activity_events
raw_workout_events
```

---

# Deliverable 2

## Daily Feature Generation

### Goal

Aggregate raw data into daily physiological summaries.

### Success Criteria

One row per day containing:

| Domain | Variables |
|----------|----------|
| Sleep | Duration |
| Cardiovascular | HRV, resting HR |
| Activity | Steps, active calories |
| Exercise | Exercise minutes |
| Workouts | Workout duration |

### Output

```text
daily_modeling_dataset
```

---

# Deliverable 3

## Exploratory Analysis

### Goal

Understand relationships between physiological variables.

### Questions

- Does sleep predict HRV?
- Does activity predict HRV?
- Does workout volume affect resting HR?

### Success Criteria

Generate exploratory visualizations and summary statistics.

---

# Deliverable 4

## Baseline Prediction Model

### Goal

Predict future physiological outcomes.

### Initial Targets

| Target |
|----------|
| Next-day HRV |
| Next-day resting HR |
| Next-night sleep duration |

### Baseline Models

| Model |
|----------|
| Linear Regression |
| Random Forest |
| XGBoost |

### Success Criteria

Model performs better than a naïve baseline.

---

# Deliverable 5

## Dashboard

### Goal

Create a simple interactive dashboard.

### Required Pages

| Page | Purpose |
|----------|----------|
| Overview | Current physiological state |
| Trends | Historical physiological trends |
| Predictions | Future physiological predictions |

### Success Criteria

Dashboard updates automatically when new data is ingested.

---

# Repository Structure

```text
human-dashboard/
│
├── docs/
│   ├── proposal.md
│   ├── data_schema.md
│   ├── mvp_plan.md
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

# Milestones

## Week 1

### Goal

Apple Health ingestion pipeline.

### Deliverables

- XML parser
- Raw tables
- Initial validation

---

## Week 2

### Goal

Feature engineering pipeline.

### Deliverables

- Daily feature table
- Data quality checks

---

## Week 3

### Goal

Exploratory analysis.

### Deliverables

- Trend visualizations
- Correlation analysis

---

## Week 4

### Goal

Baseline predictive modeling.

### Deliverables

- HRV prediction
- Resting HR prediction
- Sleep prediction

---

## Week 5

### Goal

Dashboard implementation.

### Deliverables

- Overview page
- Trends page
- Prediction page

---

# Non-Goals

The MVP is not intended to:

- Diagnose medical conditions
- Replace healthcare advice
- Infer mood
- Infer emotions
- Infer psychological state
- Estimate work intensity
- Estimate recovery scores

The purpose of the MVP is solely to validate passive physiological modeling using Apple Health data.

---

# Exit Criteria

The MVP is complete when:

- Apple Health data is ingested automatically
- Daily physiological features are generated automatically
- Historical physiological trends can be visualized
- Future physiological outcomes can be predicted
- New exports can be processed with minimal manual effort