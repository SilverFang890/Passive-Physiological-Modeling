# Decisions Log
## Human Dashboard

This document records major architectural, scientific, and product decisions made throughout the project.

The goal is to prevent repeatedly revisiting the same design questions and to provide historical context for future changes.

---

# Status Definitions

| Status | Meaning |
|----------|----------|
| Accepted | Active project decision |
| Deferred | Postponed for future evaluation |
| Rejected | Explicitly excluded |
| Under Review | Open research question |

---

# D001
## Project Focus

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Initial Planning |
| Owner | Samuel Eun |

### Decision

The project will focus on physiological recovery modeling rather than general wellness tracking.

### Rationale

Recovery is:

- Physiologically measurable
- Passively observable
- Supported by literature
- Suitable for prediction

Wellness is too broad and difficult to operationalize.

---

# D002
## Passive Data Collection Only

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Initial Planning |

### Decision

The system will rely primarily on passive sensing.

### Rationale

Long-term adherence decreases significantly when users must manually enter data.

The project aims to continue functioning even when the user takes no action.

### Implications

Preferred:

- Apple Health
- Apple Watch
- Calendar
- Weather
- Location

Avoid:

- Journals
- Daily surveys
- Mood ratings

---

# D003
## No Mood Prediction

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Literature Review |

### Decision

The project will not attempt to predict mood or emotional state.

### Rationale

Mood lacks objective ground truth without self-report.

Existing research typically requires subjective labels.

### Revisit Conditions

If a passive and validated mood proxy is identified.

---

# D004
## Apple Health as Source of Truth

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | MVP Planning |

### Decision

Apple Health will be the primary physiological data source.

### Rationale

Apple Health aggregates:

- Sleep
- HRV
- Heart rate
- Activity
- Workouts

into a unified ecosystem.

This simplifies ingestion and standardizes data collection.

---

# D005
## No Strava Dependency

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | MVP Planning |

### Decision

The project will not depend on Strava.

### Rationale

Exercise behavior is inconsistent.

All exercise modalities are already represented within Apple Health.

### Implications

Workout features will originate from Apple Health exports.

---

# D006
## Daily Modeling Grain

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Schema Design |

### Decision

One row in the primary modeling table represents one day.

### Rationale

Recovery processes occur over daily timescales.

Primary targets are:

- Next-day HRV
- Next-day resting HR
- Next-night sleep

### Alternatives Considered

| Alternative | Outcome |
|-------------|-------------|
| Hourly modeling | Rejected |
| Minute-level modeling | Rejected |

---

# D007
## Predict Raw Physiological Variables First

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Proposal Design |

### Decision

Model raw physiological outcomes before creating composite scores.

### Initial Targets

- HRV
- Resting HR
- Sleep duration

### Rationale

Composite recovery scores introduce subjective weighting choices.

Raw physiological variables are directly measurable.

---

# D008
## Recovery Score Deferred

| Field | Value |
|---------|---------|
| Status | Deferred |
| Date | Proposal Design |

### Decision

Do not create a recovery score during MVP development.

### Rationale

Insufficient evidence currently exists to justify a weighting scheme.

### Revisit Conditions

After exploratory analysis and feature validation.

---

# D009
## Work Duration and Work Intensity Are Separate Problems

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | System Design |

### Decision

Model work duration and work intensity independently.

### Rationale

Two shifts with equal duration may have very different physiological costs.

### Example

| Shift | Duration | Workload |
|----------|----------|----------|
| Lunch Shift | 6 Hours | Low |
| Friday Dinner Rush | 6 Hours | High |

---

# D010
## Work Estimation Deferred

| Field | Value |
|---------|---------|
| Status | Deferred |
| Date | MVP Planning |

### Decision

Work duration estimation will not be included in MVP.

### Rationale

Requires:

- Calendar integration
- Location data
- Behavioral inference

The MVP should first validate physiological modeling.

---

# D011
## Location Data Deferred

| Field | Value |
|---------|---------|
| Status | Deferred |
| Date | Schema Design |

### Decision

Location data will not be included in MVP.

### Rationale

Location improves work estimation but is not required for initial physiological modeling.

### Future Uses

- Work detection
- Commute estimation
- Context awareness

---

# D012
## Personalized Modeling

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Literature Review |

### Decision

Models will be trained on a single individual.

### Rationale

Physiological baselines differ substantially between people.

The objective is personal insight rather than population-level generalization.

---

# D013
## Preserve Raw Data

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | Schema Design |

### Decision

Raw imported records will always be retained.

### Rationale

Feature engineering strategies may change.

Deleting raw data makes future improvements impossible.

### Implications

Maintain separate:

- Raw tables
- Feature tables
- Modeling tables

---

# D014
## MVP First, Product Later

| Field | Value |
|---------|---------|
| Status | Accepted |
| Date | MVP Planning |

### Decision

The first goal is validating the science, not building a production application.

### MVP Success

- Apple Health ingestion
- Daily feature generation
- Physiological forecasting
- Basic dashboard

### Explicitly Not Required

- Authentication
- Cloud infrastructure
- Mobile app
- Payments
- Multi-user support

---

# Open Questions

| ID | Question | Status |
|---------|---------|---------|
| OQ001 | How should work intensity be estimated? | Under Review |
| OQ002 | How should recovery be summarized? | Under Review |
| OQ003 | Which prediction horizon is most useful? | Under Review |
| OQ004 | How should location be incorporated? | Under Review |
| OQ005 | Should weather improve predictive performance? | Under Review |