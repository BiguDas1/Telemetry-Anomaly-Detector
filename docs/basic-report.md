# Basic Technical Report: Telemetry Anomaly Detector (TRL-3)

## 1. Objective
Build a working prototype capable of reading time-series equipment telemetry (`temperature_c`, `vibration_mm_s`, `current_a`), detecting abnormal readings using threshold and sudden-change checks, assigning severity levels, and exporting an alert log.

## 2. How the Prototype Works
1. **Input Ingestion:** Reads timestamped sensor rows from `data/sample_telemetry.csv` using Python's `csv.DictReader`.
2. **Validation & Parsing:** Converts telemetry fields to floats and flags missing or malformed entries with a `HIGH` severity alert rather than crashing.
3. **Anomaly Detection:**
   - **Threshold Check:** Flags values exceeding safe limits (`temperature_c > 60.0`, `vibration_mm_s > 5.0`, `current_a > 10.0`).
   - **Spike / Rate-of-Change Check:** Compares each metric against the previous reading for the same `device_id` and flags abrupt jumps.
4. **Alert Output:** Prints clear console alerts and writes structured results to `data/alerts_report.csv`.

## 3. Current Test Results
- Tested against `data/sample_telemetry.csv` containing baseline normal readings alongside elevated temperature, high vibration, and high current draw samples.
- Successfully separates normal operating rows from anomalous rows and records actionable findings.

## 4. Current Limitations (To Address in TRL-4)
- Thresholds and spike limits are currently static constants rather than adaptive or ML-based baselines.
- Input is file-based CSV rather than a live streaming socket/MQTT feed or visual dashboard.
- Needs broader edge-case test datasets (e.g., multi-device streams, missing timestamps, and longer runs).

## 5. Next Steps Toward TRL-4 & TRL-5
- Add unit/edge-case test data, a clean summary view, and a short demo video (`TRL-4`).
- Prepare presentation slides, finalize documentation, demonstrate at a college event or to an industry reviewer, and upload the report to the evaluation portal (`TRL-5`).
