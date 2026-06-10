# Literature Review
## Human Dashboard: Passive Physiological Recovery Modeling Through Digital Phenotyping

---

# Purpose

This document summarizes the scientific literature supporting the design decisions made throughout Human Dashboard.

The objective is not to provide a comprehensive review of all digital health research, but rather to justify the core assumptions, data sources, target variables, and modeling choices used throughout the project.

Specifically, this review addresses:

1. Whether passive sensing can support physiological modeling.
2. Why HRV is selected as a primary target variable.
3. Why sleep and activity are important predictors.
4. Whether Apple Watch measurements are sufficiently reliable.
5. Why subjective mood labels are excluded.
6. Why personalized models are preferred over population-level models.

---

# Summary of Findings

| Finding | Evidence Strength | Project Impact |
|----------|----------|----------|
| Passive sensing can identify meaningful behavioral and physiological patterns | Strong | Supports overall project |
| HRV is associated with stress and recovery processes | Strong | Supports HRV target selection |
| Sleep strongly influences physiological recovery | Strong | Supports sleep feature engineering |
| Activity and movement patterns contain useful predictive information | Strong | Supports activity features |
| Apple Watch measurements are sufficiently reliable for longitudinal monitoring | Moderate-Strong | Supports Apple Health as primary source |
| Mood prediction requires subjective ground truth | Strong | Supports exclusion of mood modeling |
| Personalized models outperform generalized approaches in many wearable contexts | Strong | Supports single-subject modeling |

---

# 1. Digital Phenotyping

## Definition

Digital phenotyping refers to the continuous measurement of human behavior and physiology using data collected from smartphones, wearables, sensors, and other personal devices.

Rather than relying on surveys or laboratory measurements, digital phenotyping seeks to understand human health and behavior through passive sensing.

---

## Evidence

A systematic review of digital phenotyping for stress, anxiety, and depression found evidence that smartphone sensors can identify behavioral patterns associated with psychological states.

> "The reviewed studies provided evidence that smartphone sensors are effective in identifying behavioral patterns associated with stress, anxiety, and mild depression."

**Source:**
- Arrivillaga et al. (2024)
- https://pubmed.ncbi.nlm.nih.gov/38780995/

A 2025 review in Nature Digital Medicine describes digital phenotyping as:

> "an innovative health monitoring method that utilizes smart devices, sensors, and mobile apps to continuously and real-time collect data."

**Source:**
- Xu et al. (2025)
- https://www.nature.com/articles/s41746-025-01602-5
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11977243/

---

## Implication for Human Dashboard

The overall architecture of Human Dashboard follows a digital phenotyping framework.

The project seeks to infer physiological state using passive sensing alone rather than relying on active user participation.

---

# 2. Heart Rate Variability (HRV)

## Background

Heart Rate Variability (HRV) measures variation in the interval between successive heartbeats.

HRV reflects autonomic nervous system activity and is commonly used as an indicator of physiological stress and recovery.

---

## Evidence

Kim et al. (2018) performed a meta-analysis examining HRV as an indicator of psychological stress.

The authors concluded that lower HRV is consistently associated with higher stress levels and that HRV provides meaningful information regarding autonomic nervous system regulation.

**Source:**
- Kim et al. (2018)
- Stress and Heart Rate Variability: A Meta-Analysis and Review of the Literature
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5900369/

Additional work examining wearable-derived HRV notes that HRV reflects autonomic nervous system activity and can be monitored using wearable devices.

**Source:**
- Lee et al. (2023)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10742885/

---

## Limitations

HRV should not be interpreted as a direct measure of stress.

Many factors influence HRV including:

- Sleep
- Physical activity
- Illness
- Alcohol consumption
- Circadian timing
- Hydration

As a result, HRV is best interpreted longitudinally and relative to an individual's baseline.

---

## Implication for Human Dashboard

HRV is selected as the primary physiological outcome variable.

The objective is not to infer psychological stress directly but rather to model physiological recovery dynamics.

---

# 3. Sleep and Recovery

## Background

Sleep is one of the most consistently studied drivers of physiological recovery.

Poor sleep affects autonomic nervous system function and cardiovascular regulation.

---

## Evidence

Research examining sleep deprivation and HRV demonstrates that inadequate sleep alters autonomic regulation and affects physiological recovery processes.

**Source:**
- Effects of Sleep Deprivation on Heart Rate Variability (2025)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12394884/

Multiple digital health studies also identify sleep duration as one of the most frequently used passive sensing variables.

**Source:**
- JMIR Digital Health Review (2025)
- https://www.jmir.org/2025/1/e77066

---

## Implication for Human Dashboard

Sleep metrics will be treated as first-class predictors.

Important features include:

| Feature |
|----------|
| Sleep duration |
| Sleep timing |
| Sleep consistency |
| Sleep stage composition |
| Sleep interruptions |

---

# 4. Activity and Behavioral Features

## Background

Physical activity is among the most commonly used feature categories in passive sensing research.

Movement patterns provide indirect information about recovery, workload, fatigue, and daily behavior.

---

## Evidence

The JMIR review found that the most frequently used passive sensing features included:

- Heart rate
- Movement index
- Step count
- Total sleep time

**Source:**
- JMIR Digital Health Review (2025)
- https://www.jmir.org/2025/1/e77066

---

## Implication for Human Dashboard

The MVP will include:

| Feature |
|----------|
| Steps |
| Active calories |
| Exercise minutes |
| Workout duration |
| Workout frequency |

These features are both passively measurable and well-supported in the literature.

---

# 5. Wearable Device Reliability

## Background

Consumer wearables introduce measurement error relative to clinical devices.

The key question is whether measurements are sufficiently reliable for longitudinal monitoring.

---

## Evidence

A 2025 validation study found that Apple Watch demonstrated a high level of validity for measuring R-R intervals and heart rate in healthy adults.

**Source:**
- https://www.mdpi.com/1424-8220/25/8/2380

A second study evaluating Apple Watch Series 9 and Ultra 2 found that:

- Resting heart rate measurements were highly accurate
- HRV measurements tended to be lower than laboratory references
- Longitudinal monitoring remained feasible

**Source:**
- https://www.mdpi.com/1424-8220/24/19/6220

---

## Implication for Human Dashboard

Apple Health will serve as the primary source of physiological data.

The project emphasizes:

- Relative changes
- Longitudinal trends
- Personal baselines

rather than absolute physiological thresholds.

---

# 6. Why Mood Prediction Is Excluded

## Background

Many digital phenotyping studies seek to predict depression, anxiety, or mood.

However, these studies typically require self-reported labels for training and validation.

---

## Evidence

The digital phenotyping literature consistently relies on self-reported mood, symptom, or survey data as ground truth.

**Source:**
- Arrivillaga et al. (2024)
- https://pubmed.ncbi.nlm.nih.gov/38780995/

Without subjective labels, mood lacks a clear objective validation target.

This creates a fundamental ground-truth problem.

---

## Implication for Human Dashboard

The project intentionally excludes:

- Mood prediction
- Happiness prediction
- Anxiety prediction
- Emotional state prediction

Instead, it focuses on objective physiological outcomes.

---

# 7. Personalized Modeling

## Background

Human physiology varies substantially across individuals.

A physiological state that is normal for one person may be abnormal for another.

---

## Evidence

Reviews of passive sensing systems repeatedly identify individual variability as a major challenge for generalized models.

**Source:**
- JMIR Digital Health Review (2025)
- https://www.jmir.org/2025/1/e77066

Many wearable studies emphasize the importance of individual baselines when interpreting physiological measurements.

---

## Implication for Human Dashboard

Human Dashboard adopts a personalized modeling approach.

Models are trained to learn patterns from a single individual rather than attempting to generalize across populations.

---

# 8. Design Decisions Supported by Literature

| Decision | Supporting Literature |
|----------|----------|
| Use passive sensing only | Digital phenotyping literature |
| Use HRV as primary outcome | Kim et al. (2018) |
| Use sleep as a major predictor | Sleep and HRV literature |
| Use activity features | JMIR passive sensing review |
| Use Apple Health as primary source | Apple Watch validation studies |
| Avoid mood prediction | Ground-truth limitations in digital phenotyping |
| Use personalized models | Individual variability findings |

---

# 9. Open Research Questions

Several project components are not strongly supported by existing literature and represent opportunities for exploration.

## Work Duration Estimation

Can actual work duration be inferred from wearable and behavioral signals?

Current literature is limited.

---

## Work Intensity Estimation

Can occupational workload be estimated using:

- Steps
- Heart rate
- Active calories
- Standing time

This appears underexplored relative to exercise physiology.

---

## Recovery Forecasting

How accurately can future physiological recovery be predicted from passive sensing alone?

Potential prediction horizons:

- 24 hours
- 48 hours
- 72 hours

---

# References

1. Arrivillaga C, et al. Digital Phenotyping for Stress, Anxiety, and Mild Depression. 2024. https://pubmed.ncbi.nlm.nih.gov/38780995/

2. Xu X, et al. The Comprehensive Clinical Benefits of Digital Phenotyping. 2025. https://www.nature.com/articles/s41746-025-01602-5

3. Kim HG, et al. Stress and Heart Rate Variability: A Meta-Analysis and Review of the Literature. 2018. https://pmc.ncbi.nlm.nih.gov/articles/PMC5900369/

4. Lee S, et al. Heart Rate Variability Measurement through a Smart Wearable Device. 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10742885/

5. Effects of Sleep Deprivation on Heart Rate Variability. 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12394884/

6. Passive Sensing for Mental Health Monitoring Using Machine Learning. 2025. https://www.jmir.org/2025/1/e77066

7. Validity of Heart Rate Variability Measured with Apple Watch Compared to Laboratory Measure. 2025. https://www.mdpi.com/1424-8220/25/8/2380

8. The Validity of Apple Watch Series 9 and Ultra 2 for Serial HRV Monitoring. 2024. https://www.mdpi.com/1424-8220/24/19/6220