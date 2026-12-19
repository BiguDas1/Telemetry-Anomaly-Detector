# Telemetry Anomaly Detector

![TRL Status](https://img.shields.io/badge/TRL-Level%202%20(Partial%20Prototype)-yellow)
![Stage](https://img.shields.io/badge/Project%20Stage-4--2%20In%20Progress-blue)

## 1. Problem Statement
Machines, motors, and monitoring systems produce continuous sensor readings such as temperature, vibration, and electrical current. Waiting for manual checks or severe breakdowns causes unexpected downtime, equipment damage, and higher maintenance costs.

## 2. Proposed Solution
**Telemetry Anomaly Detector** ingests structured sensor telemetry logs, validates readings, and flags threshold breaches or invalid values early so operators can investigate before failure occurs.

## 3. Repository Structure
```text
├── data/
│   └── sample_telemetry.csv    # Sample sensor readings with normal and abnormal rows
├── docs/
│   └── concept-note.md         # TRL-1 problem statement and concept notes
├── src/
│   └── anomaly_detector.py     # TRL-2 partial prototype for threshold anomaly checks
└── README.md                   # Project overview, setup, and roadmap
 
BY BIGU DAS 