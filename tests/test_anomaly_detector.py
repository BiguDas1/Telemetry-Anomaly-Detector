import csv
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from anomaly_detector import run_pipeline


def write_csv(path: Path, rows: list[dict]) -> None:
    fieldnames = ["timestamp", "device_id", "temperature_c", "vibration_mm_s", "current_a"]
    with open(path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def test_pipeline_detects_thresholds_spikes_and_bad_rows() -> None:
    sample_rows = [
        {
            "timestamp": "2026-11-29T10:00:00Z",
            "device_id": "MOTOR-01",
            "temperature_c": "45.0",
            "vibration_mm_s": "2.0",
            "current_a": "6.5",
        },
        {
            "timestamp": "2026-11-29T10:01:00Z",
            "device_id": "MOTOR-01",
            "temperature_c": "62.5",
            "vibration_mm_s": "2.2",
            "current_a": "6.8",
        },
        {
            "timestamp": "2026-11-29T10:02:00Z",
            "device_id": "MOTOR-01",
            "temperature_c": "62.5",
            "vibration_mm_s": "5.8",
            "current_a": "11.2",
        },
        {
            "timestamp": "2026-11-29T10:03:00Z",
            "device_id": "MOTOR-02",
            "temperature_c": "BAD_NUM",
            "vibration_mm_s": "1.5",
            "current_a": "5.0",
        },
    ]

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir)
        in_csv = tmp_path / "telemetry.csv"
        out_csv = tmp_path / "alerts.csv"
        write_csv(in_csv, sample_rows)

        alerts = run_pipeline(str(in_csv), str(out_csv))
        assert out_csv.exists(), "Expected alerts CSV to be created"
        assert len(alerts) == 3, f"Expected 3 alert rows, got {len(alerts)}"
        assert alerts[0]["severity"] == "HIGH"
        assert "temperature_c=62.5 exceeded threshold" in alerts[0]["findings"]
        assert "vibration_mm_s=5.8 exceeded threshold" in alerts[1]["findings"]
        assert "Invalid or missing numeric reading" in alerts[2]["findings"]


if __name__ == "__main__":
    test_pipeline_detects_thresholds_spikes_and_bad_rows()
    print("All TRL-4 prototype checks passed.")
