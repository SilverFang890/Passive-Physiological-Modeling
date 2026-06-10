# Data Schema
## Human Dashboard

# 1. Design Principles

| Principle | Decision |
|---|---|
| Preserve raw data | Store imported records before transforming |
| Use daily modeling grain | One row per day for recovery prediction |
| Avoid subjective labels | Targets come from passive physiological data |
| Separate raw, feature, and model tables | Keeps pipeline clean |
| Track reliability | Every inferred feature should have confidence metadata |

---

# 2. Data Layers

| Layer | Purpose |
|---|---|
| Raw Event Layer | Stores original imported records |
| Feature Layer | Aggregates raw data into usable features |
| Modeling Layer | Stores prediction-ready daily records |
| Output Layer | Stores predictions, scores, and explanations |

---

# 3. Raw Tables

## `raw_sleep_events`

| Column | Type | Description |
|---|---|---|
| sleep_event_id | string | Unique event ID |
| source | string | Apple Health |
| start_time | datetime | Sleep start |
| end_time | datetime | Sleep end |
| sleep_stage | string | asleep, awake, core, deep, REM, etc. |
| duration_minutes | float | Event duration |
| source_device | string | Apple Watch / iPhone |
| created_at | datetime | Import timestamp |

---

## `raw_hrv_events`

| Column | Type | Description |
|---|---|---|
| hrv_event_id | string | Unique event ID |
| source | string | Apple Health |
| timestamp | datetime | Measurement time |
| hrv_ms | float | HRV value in milliseconds |
| hrv_type | string | Usually SDNN in Apple Health |
| source_device | string | Measurement device |
| created_at | datetime | Import timestamp |

---

## `raw_heart_rate_events`

| Column | Type | Description |
|---|---|---|
| heart_rate_event_id | string | Unique event ID |
| source | string | Apple Health |
| timestamp | datetime | Measurement time |
| heart_rate_bpm | float | Heart rate |
| context | string | resting, walking, workout, unknown |
| source_device | string | Measurement device |
| created_at | datetime | Import timestamp |

---

## `raw_activity_events`

| Column | Type | Description |
|---|---|---|
| activity_event_id | string | Unique event ID |
| source | string | Apple Health |
| start_time | datetime | Activity window start |
| end_time | datetime | Activity window end |
| metric_type | string | steps, active_energy, stand_minutes, exercise_minutes |
| value | float | Measurement value |
| unit | string | count, kcal, minutes |
| source_device | string | Measurement device |
| created_at | datetime | Import timestamp |

---

## `raw_workout_events`

| Column | Type | Description |
|---|---|---|
| workout_id | string | Unique workout ID |
| source | string | Apple Health |
| workout_type | string | strength training, running, walking, etc. |
| start_time | datetime | Workout start |
| end_time | datetime | Workout end |
| duration_minutes | float | Workout duration |
| active_energy_kcal | float | Active calories |
| total_energy_kcal | float | Total calories, if available |
| distance_meters | float | Distance, if available |
| avg_hr_bpm | float | Average workout HR, if available |
| max_hr_bpm | float | Max workout HR, if available |
| source_device | string | Measurement device |
| created_at | datetime | Import timestamp |

---

## `raw_calendar_events`

| Column | Type | Description |
|---|---|---|
| calendar_event_id | string | Calendar event ID |
| source | string | Google Calendar / Apple Calendar |
| title | string | Event title |
| start_time | datetime | Scheduled start |
| end_time | datetime | Scheduled end |
| duration_minutes | float | Scheduled duration |
| event_category | string | work, class, social, travel, other |
| location | string | Event location, if available |
| created_at | datetime | Import timestamp |

---

## `raw_weather_daily`

| Column | Type | Description |
|---|---|---|
| date | date | Calendar date |
| source | string | Weather API |
| temp_high_f | float | Daily high temperature |
| temp_low_f | float | Daily low temperature |
| temp_avg_f | float | Daily average temperature |
| humidity_avg | float | Average humidity |
| precipitation_inches | float | Rainfall |
| daylight_minutes | float | Daylight duration |
| created_at | datetime | Import timestamp |

---

# 4. Feature Tables

## `daily_sleep_features`

| Column | Type | Description |
|---|---|---|
| date | date | Sleep date |
| sleep_duration_minutes | float | Total sleep duration |
| sleep_start_time | datetime | Main sleep start |
| sleep_end_time | datetime | Main sleep end |
| sleep_midpoint_time | datetime | Midpoint of main sleep |
| awake_minutes | float | Time awake during sleep window |
| rem_minutes | float | REM sleep duration |
| deep_minutes | float | Deep sleep duration |
| core_minutes | float | Core sleep duration |
| sleep_efficiency | float | Sleep duration / time in bed |
| sleep_consistency_score | float | Deviation from usual sleep timing |
| sleep_data_confidence | float | Confidence from 0 to 1 |

---

## `daily_cardio_features`

| Column | Type | Description |
|---|---|---|
| date | date | Calendar date |
| hrv_mean_ms | float | Mean HRV |
| hrv_median_ms | float | Median HRV |
| hrv_morning_ms | float | Morning HRV |
| resting_hr_bpm | float | Resting heart rate |
| walking_hr_bpm | float | Walking heart rate |
| heart_rate_mean_bpm | float | Daily mean HR |
| heart_rate_max_bpm | float | Daily max HR |
| heart_rate_min_bpm | float | Daily min HR |
| cardio_data_confidence | float | Confidence from 0 to 1 |

---

## `daily_activity_features`

| Column | Type | Description |
|---|---|---|
| date | date | Calendar date |
| steps | int | Total steps |
| active_energy_kcal | float | Active calories |
| exercise_minutes | float | Exercise minutes |
| standing_hours | float | Standing hours |
| workout_count | int | Number of workouts |
| workout_minutes | float | Total workout duration |
| workout_energy_kcal | float | Workout active energy |
| activity_data_confidence | float | Confidence from 0 to 1 |

---

## `daily_calendar_features`

| Column | Type | Description |
|---|---|---|
| date | date | Calendar date |
| total_scheduled_minutes | float | Total scheduled time |
| work_scheduled_minutes | float | Scheduled work time |
| class_scheduled_minutes | float | Scheduled class time |
| social_scheduled_minutes | float | Scheduled social time |
| travel_scheduled_minutes | float | Scheduled travel time |
| latest_event_end_time | datetime | Last scheduled event end |
| calendar_data_confidence | float | Confidence from 0 to 1 |

---

# 5. Work Estimation Tables

## `estimated_work_shifts`

| Column | Type | Description |
|---|---|---|
| estimated_shift_id | string | Unique shift estimate ID |
| date | date | Shift date |
| scheduled_start_time | datetime | Calendar start |
| scheduled_end_time | datetime | Calendar end |
| estimated_start_time | datetime | Inferred start |
| estimated_end_time | datetime | Inferred end |
| scheduled_duration_minutes | float | Calendar duration |
| estimated_duration_minutes | float | Inferred duration |
| duration_error_minutes | float | Difference between scheduled and estimated duration |
| is_closing_shift | boolean | Shift ends late |
| is_double_shift | boolean | Multiple work blocks detected |
| duration_confidence | float | Confidence from 0 to 1 |

---

## `work_intensity_features`

| Column | Type | Description |
|---|---|---|
| estimated_shift_id | string | Linked shift ID |
| date | date | Shift date |
| shift_steps | int | Steps during shift |
| shift_active_energy_kcal | float | Active calories during shift |
| shift_avg_hr_bpm | float | Average HR during shift |
| shift_max_hr_bpm | float | Max HR during shift |
| shift_standing_minutes | float | Standing time during shift |
| shift_hr_above_baseline | float | HR elevation above daily baseline |
| shift_strain_index | float | Derived workload score |
| intensity_class | string | low, medium, high |
| intensity_confidence | float | Confidence from 0 to 1 |

---

# 6. Modeling Table

## `daily_modeling_dataset`

One row represents one day.

| Column | Type | Description |
|---|---|---|
| date | date | Calendar date |
| sleep_duration_minutes | float | Sleep duration |
| sleep_efficiency | float | Sleep efficiency |
| hrv_mean_ms | float | HRV |
| resting_hr_bpm | float | Resting HR |
| steps | int | Daily steps |
| active_energy_kcal | float | Active calories |
| exercise_minutes | float | Exercise minutes |
| workout_minutes | float | Workout duration |
| work_scheduled_minutes | float | Scheduled work |
| estimated_work_minutes | float | Estimated actual work |
| shift_strain_index | float | Estimated work intensity |
| is_closing_shift | boolean | Closing shift flag |
| temp_avg_f | float | Average temperature |
| humidity_avg | float | Average humidity |
| daylight_minutes | float | Daylight |
| target_next_day_hrv_ms | float | Next-day HRV |
| target_next_day_resting_hr_bpm | float | Next-day resting HR |
| target_next_night_sleep_minutes | float | Next-night sleep duration |

---

# 7. Prediction Output Tables

## `recovery_predictions`

| Column | Type | Description |
|---|---|---|
| prediction_id | string | Unique prediction ID |
| date | date | Date prediction was made |
| prediction_target | string | hrv, resting_hr, sleep_duration |
| prediction_horizon | string | next_day, next_night |
| predicted_value | float | Model prediction |
| actual_value | float | Actual value once available |
| absolute_error | float | Prediction error |
| model_name | string | Model used |
| model_version | string | Version ID |
| created_at | datetime | Prediction timestamp |

---

## `model_explanations`

| Column | Type | Description |
|---|---|---|
| explanation_id | string | Unique explanation ID |
| prediction_id | string | Linked prediction |
| feature_name | string | Feature contributing to prediction |
| feature_value | float | Feature value |
| contribution_score | float | SHAP or importance value |
| direction | string | increased or decreased prediction |
| created_at | datetime | Timestamp |

---

# 8. Reliability Tracking

## `data_quality_log`

| Column | Type | Description |
|---|---|---|
| log_id | string | Unique log ID |
| date | date | Date evaluated |
| table_name | string | Table checked |
| metric_name | string | Quality metric |
| metric_value | float | Metric result |
| issue_flag | boolean | Whether issue was detected |
| notes | string | Optional notes |

---

# 9. Reliability Scores

| Feature Group | Initial Reliability | Notes |
|---|---:|---|
| Sleep duration | 0.85 | Usually reliable if watch is worn |
| HRV | 0.75 | Sampling may be sparse |
| Resting HR | 0.85 | Reliable with consistent wear |
| Steps | 0.90 | Strong passive measure |
| Active energy | 0.70 | Device-estimated |
| Work schedule | 0.60 | Planned, not actual |
| Estimated work duration | 0.50 | Requires validation |
| Work intensity | 0.45 | Most experimental feature |
| Weather | 0.95 | External API source |

---

# 10. MVP Schema

For the first implementation, only build these tables:

| Table | Priority |
|---|---|
| raw_sleep_events | Required |
| raw_hrv_events | Required |
| raw_heart_rate_events | Required |
| raw_activity_events | Required |
| raw_workout_events | Required |
| daily_sleep_features | Required |
| daily_cardio_features | Required |
| daily_activity_features | Required |
| daily_modeling_dataset | Required |

Calendar, weather, and work estimation can come after the Apple Health pipeline works.