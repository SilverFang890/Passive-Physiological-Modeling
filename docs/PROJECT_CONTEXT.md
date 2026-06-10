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