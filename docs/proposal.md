# Human Dashboard
## Passive Physiological Recovery Modeling Through Digital Phenotyping

**Author:** Samuel Eun

---

# Executive Summary

Human Dashboard is a personal digital phenotyping platform that integrates physiological, behavioral, occupational, and environmental data to model recovery and physiological stress.

The project focuses on objective wearable-derived outcomes rather than subjective self-reported mood. Its primary goal is to identify which factors most strongly influence recovery and to predict future physiological state using passive sensing alone.

The long-term vision is to create a passive personal analytics system capable of answering questions such as:

- Why was my recovery poor today?
- Which work shifts impact me the most?
- What factors consistently improve sleep and recovery?
- Can tomorrow's physiological state be predicted from today's behavior?

---

# Problem Statement

Modern wearable devices collect large quantities of health data but provide limited explanation for why physiological metrics change over time.

Most applications focus on descriptive summaries rather than identifying the behavioral, occupational, and environmental drivers of recovery.

This project aims to develop a framework for understanding and predicting physiological recovery using passive sensing alone.

---

# Research Questions

| ID | Question |
|------|------|
| RQ1 | Which behavioral, occupational, and environmental factors are associated with physiological recovery? |
| RQ2 | Can actual work duration be estimated using passive sensing? |
| RQ3 | Can work intensity be estimated using passive sensing? |
| RQ4 | Can future physiological recovery be predicted using passive sensing alone? |

---

# Project Scope

## Included

| Category | Description |
|-----------|-------------|
| Physiological Modeling | HRV, resting heart rate, sleep metrics |
| Behavioral Modeling | Activity and workout analysis |
| Occupational Modeling | Work duration and intensity estimation |
| Environmental Modeling | Weather and seasonal effects |
| Predictive Modeling | Future recovery forecasting |
| Explainability | Identification of recovery drivers |

## Excluded (Version 1)

| Category | Reason |
|-----------|-------------|
| Mood Prediction | Requires subjective ground truth |
| Mood Surveys | Active user input |
| Daily Journaling | Active user input |
| Nutrition Tracking | Not reliably passive |
| Calorie Logging | High user burden |
| Alcohol Logging | No reliable passive source |

---

# Physiological Targets

## Primary Targets

| Variable | Description |
|-----------|-------------|
| Next-Day HRV | Heart rate variability measured on the following day |
| Next-Day Resting HR | Resting heart rate measured on the following day |
| Next-Night Sleep Duration | Total sleep duration for the following night |
| Next-Night Sleep Quality | Sleep continuity and efficiency metrics |

## Deferred Targets

| Variable | Status |
|-----------|---------|
| Recovery Score | Future research phase |
| Physiological Stress Score | Future research phase |
| Recovery Classification | Future research phase |

---

# Data Sources

## Apple Health

Primary source of physiological and activity data.

| Domain | Variables |
|----------|----------|
| Sleep | Duration, timing, stages, interruptions |
| Cardiovascular | HRV, resting HR, walking HR |
| Activity | Steps, active calories, exercise minutes, standing hours |
| Workouts | Workout type, duration, energy expenditure |

**Reliability:** High

---

## Calendar

Primary source of planned behavior.

| Variables |
|------------|
| Scheduled work shifts |
| Classes |
| Social events |
| Travel |

**Reliability:** Medium

Calendar reflects intended behavior rather than actual behavior.

---

## Weather

Environmental context.

| Variables |
|------------|
| Temperature |
| Humidity |
| Rainfall |
| Daylight duration |

**Reliability:** High

---

# System Architecture

Apple Health
Calendar
Weather
↓
Raw Data Warehouse
↓
Feature Engineering
↓
Daily Feature Table
↓
Work Estimation
↓
Recovery Modeling
↓
Prediction Models
↓
Dashboard

---

# Data Architecture

The project consists of two data layers.

## Raw Event Layer

Stores imported source data without modification.

| Table | Description |
|---------|---------|
| sleep_events | Individual sleep sessions |
| heart_rate_events | Raw heart rate observations |
| hrv_events | HRV measurements |
| workout_events | Workout records |
| calendar_events | Calendar events |
| weather_events | Daily weather observations |

---

## Daily Feature Layer

One row represents one day.

| Domain | Example Variables |
|-----------|-----------|
| Sleep | sleep_duration, sleep_start, sleep_end |
| Cardiovascular | hrv, resting_hr |
| Activity | steps, active_calories, exercise_minutes |
| Work | estimated_shift_hours, shift_intensity |
| Environment | temperature, humidity |
| Targets | next_day_hrv, next_day_resting_hr |

---

# Core Subprojects

## A. Data Warehouse Development

### Goal

Build infrastructure for passive data collection and storage.

### Deliverables

| Deliverable |
|------------|
| Database schema |
| ETL pipelines |
| Automated imports |

---

## B. Physiological Feature Engineering

### Goal

Transform raw physiological measurements into daily features.

### Deliverables

| Deliverable |
|------------|
| Sleep metrics |
| Cardiovascular metrics |
| Activity metrics |

---

## C. Work Duration Estimation

### Goal

Estimate actual shift duration.

### Problem

Scheduled shifts frequently differ from actual time worked.

### Inputs

| Source | Features |
|----------|----------|
| Calendar | Scheduled shift times |
| Apple Health | Activity patterns |
| Apple Health | Standing time |
| Apple Health | Heart rate changes |

### Outputs

| Output |
|---------|
| Estimated shift start |
| Estimated shift end |
| Estimated shift duration |
| Confidence score |

---

## D. Work Intensity Estimation

### Goal

Estimate physiological workload during a shift.

### Problem

Two shifts of identical duration may impose significantly different physiological demands.

### Inputs

| Feature |
|----------|
| Shift duration |
| Average heart rate |
| Peak heart rate |
| Steps |
| Active calories |
| Standing hours |

### Outputs

| Output |
|---------|
| Shift Strain Index |
| Workload classification |
| Confidence score |

---

## E. Recovery Modeling

### Goal

Model relationships between daily features and future physiological outcomes.

### Candidate Models

| Model |
|----------|
| Linear Regression |
| Random Forest |
| Gradient Boosting |
| Time-Series Models |

### Outputs

| Output |
|----------|
| Predicted HRV |
| Predicted Resting HR |
| Predicted Sleep Duration |
| Feature Importance Analysis |

---

## F. Explainability Layer

### Goal

Provide interpretable explanations for model predictions.

### Example Insight

> Closing shifts are associated with reduced next-day HRV.

### Methods

| Method |
|----------|
| Feature Importance |
| SHAP Values |
| Counterfactual Analysis |

---

# Dashboard Components

| Page | Purpose |
|----------|----------|
| Today | Current physiological state |
| Trends | Long-term physiological trends |
| Work Analysis | Shift duration and workload metrics |
| Recovery Drivers | Key contributors to recovery outcomes |
| Forecasts | Future physiological predictions |

---

# Development Roadmap

| Milestone | Deliverable |
|------------|------------|
| M1 | Apple Health ingestion pipeline |
| M2 | Daily feature table generation |
| M3 | Calendar integration |
| M4 | Work duration estimation |
| M5 | Work intensity estimation |
| M6 | Recovery prediction models |
| M7 | Interactive dashboard |

---

# Design Decisions

| Decision | Rationale |
|-----------|-----------|
| No mood labels | Avoid subjective ground truth |
| No nutrition tracking | Not sustainably passive |
| Apple Health as source of truth | Captures all exercise modalities |
| One row equals one day | Matches recovery timescale |
| Predict raw physiological variables first | Avoid arbitrary recovery score construction |
| Separate duration and intensity estimation | Work duration and workload are distinct phenomena |
| Preserve raw data | Enables future feature engineering and model iteration |

---

# Success Criteria

| Category | Success Definition |
|-----------|-----------|
| Technical | Automated passive data pipeline |
| Scientific | Identification of meaningful recovery drivers |
| Modeling | Accurate prediction of physiological outcomes |
| Personal | Actionable insights that improve recovery and health |
| Portfolio | Demonstrates end-to-end health analytics and machine learning capabilities |