import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


@dataclass
class ThresholdRule:
    min_val: float
    max_val: float


DEFAULT_THRESHOLDS: Dict[str, ThresholdRule] = {
    "temperature_c": ThresholdRule(min_val=0.0, max_val=70.0),
    "vibration_mm_s": ThresholdRule(min_val=0.0, max_val=4.5),
    "current_a": ThresholdRule(min_val=0.1, max_val=8.0),
}


def detect_anomalies(
    rows: List[Dict[str, str]],
    thresholds: Dict[str, ThresholdRule] = DEFAULT_THRESHOLDS,
) -> List[Dict[str, str]]:
    """Flag rows where numeric telemetry metrics fall outside safe thresholds."""
    alerts: List[Dict[str, str]] = []

    for row in rows:
        for metric, rule in thresholds.items():
            raw_val = row.get(metric)
            if raw_val is None or raw_val == "":
                continue
            value = float(raw_val)
            if value < rule.min_val or value > rule.max_val:
                alerts.append(
                    {
                        "timestamp": row.get("timestamp", ""),
                        "device_id": row.get("device_id", ""),
                        "metric": metric,
                        "value": str(value),
                        "allowed_range": f"[{rule.min_val}, {rule.max_val}]",
                        "severity": "HIGH",
                    }
                )

    return alerts


def run_pipeline(csv_path: Path) -> List[Dict[str, str]]:
    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
    return detect_anomalies(rows)


if __name__ == "__main__":
    sample_file = Path(__file__).resolve().parent.parent / "data" / "sample_telemetry.csv"
    found_alerts = run_pipeline(sample_file)
    print(f"Total anomalies detected: {len(found_alerts)}")
    for alert in found_alerts:
        print(
            f"[{alert['severity']}] {alert['timestamp']} | {alert['device_id']} | "
            f"{alert['metric']}={alert['value']} (allowed {alert['allowed_range']})"
        )
