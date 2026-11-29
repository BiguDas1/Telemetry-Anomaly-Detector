import csv
from pathlib import Path

THRESHOLDS = {
    "temperature_c": 60.0,
    "vibration_mm_s": 5.0,
    "current_a": 10.0,
}

# Sudden jump limits between consecutive readings from the same device
SPIKE_LIMITS = {
    "temperature_c": 15.0,
    "vibration_mm_s": 3.0,
    "current_a": 4.0,
}


def run_pipeline(input_csv: str, output_csv: str) -> list[dict]:
    alerts = []
    last_values = {}
    total_rows = 0

    with open(input_csv, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row_num, row in enumerate(reader, start=2):
            total_rows += 1
            device_id = row.get("device_id", "UNKNOWN").strip() or "UNKNOWN"
            timestamp = row.get("timestamp", "UNKNOWN").strip() or "UNKNOWN"

            try:
                metrics = {
                    "temperature_c": float(row["temperature_c"]),
                    "vibration_mm_s": float(row["vibration_mm_s"]),
                    "current_a": float(row["current_a"]),
                }
            except (ValueError, KeyError, TypeError) as exc:
                alerts.append({
                    "row": row_num,
                    "timestamp": timestamp,
                    "device_id": device_id,
                    "severity": "HIGH",
                    "findings": f"Invalid or missing numeric reading ({exc})",
                })
                continue

            findings = []
            severity = "MEDIUM"

            for metric, value in metrics.items():
                limit = THRESHOLDS[metric]
                if value > limit:
                    findings.append(f"{metric}={value} exceeded threshold ({limit})")
                    severity = "HIGH"

                prev_key = (device_id, metric)
                if prev_key in last_values:
                    delta = abs(value - last_values[prev_key])
                    if delta > SPIKE_LIMITS[metric]:
                        findings.append(
                            f"{metric} sudden spike of {delta:.2f} (limit {SPIKE_LIMITS[metric]})"
                        )
                last_values[prev_key] = value

            if findings:
                alerts.append({
                    "row": row_num,
                    "timestamp": timestamp,
                    "device_id": device_id,
                    "severity": severity,
                    "findings": "; ".join(findings),
                })

    Path(output_csv).parent.mkdir(parents=True, exist_ok=True)
    with open(output_csv, mode="w", newline="", encoding="utf-8") as out_file:
        fieldnames = ["row", "timestamp", "device_id", "severity", "findings"]
        writer = csv.DictWriter(out_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(alerts)

    print(f"Processed {total_rows} telemetry rows.")
    print(f"Anomalies flagged: {len(alerts)} | Saved report to: {output_csv}")
    for alert in alerts:
        print(
            f"[{alert['severity']}] Row {alert['row']} | {alert['timestamp']} | "
            f"{alert['device_id']} -> {alert['findings']}"
        )

    return alerts


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    input_path = base_dir / "data" / "sample_telemetry.csv"
    output_path = base_dir / "data" / "alerts_report.csv"
    run_pipeline(str(input_path), str(output_path))


if __name__ == "__main__":
    main()
