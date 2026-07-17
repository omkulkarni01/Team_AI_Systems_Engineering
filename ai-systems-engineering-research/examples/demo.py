"""End-to-end SSDT demo on Airbus-flavored sample data.

Run from repo root:  python examples/demo.py
"""
import csv
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from ssdt import DigitalThread, InterfaceAnomalyDetector  # noqa: E402

DATA = pathlib.Path(__file__).resolve().parents[1] / "data"


def load(name, key, val):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return {row[key]: row[val] for row in csv.DictReader(f)}


def main():
    reqs = load("sample_requirements.csv", "req_id", "text")
    probs = {k: float(v) for k, v in
             load("sample_requirements.csv", "req_id", "base_failure_prob").items()}
    arts = load("sample_artifacts.csv", "artifact_id", "text")

    thread = DigitalThread(reqs, arts)
    thread.register_risk(probs, dependencies=[
        ("REQ-BAT-01", "REQ-PWR-02", 0.6),   # battery mass -> eclipse margin
        ("REQ-PWR-02", "REQ-PWR-01", 0.5),
        ("REQ-PWR-01", "REQ-COM-01", 0.4),   # power -> downlink
        ("REQ-PWR-01", "REQ-THM-01", 0.3),
        ("REQ-ECU-02", "REQ-ECU-01", 0.7),   # GSE loader -> ECU integrity (A400M path)
        ("REQ-IFC-02", "REQ-IFC-01", 0.4),
        ("REQ-THM-01", "REQ-NAV-01", 0.2),
    ])

    print("=" * 62)
    print("1. DIGITAL THREAD HEALTH REPORT")
    print("=" * 62)
    for k, v in thread.health_report().items():
        print(f"  {k}: {v}")

    print("\n" + "=" * 62)
    print("2. REQUIREMENT QUALITY GATE (worst offenders)")
    print("=" * 62)
    for r in sorted(thread.quality.analyze_batch(reqs), key=lambda r: r.score)[:3]:
        print(f"  {r.req_id}  score={r.score:.0f}")
        for kind, detail in r.issues:
            print(f"    - {kind}: {detail}")

    print("\n" + "=" * 62)
    print("3. RECOVERED TRACE LINKS (top 8)")
    print("=" * 62)
    for l in thread.links[:8]:
        print(f"  {l.req_id:11s} -> {l.artifact_id:15s} conf={l.confidence:.3f}")

    print("\n" + "=" * 62)
    print("4. WHAT-IF: battery mass requirement likely to fail (p=0.9)")
    print("=" * 62)
    impact = thread.change_impact("REQ-BAT-01", failure_prob=0.9)
    print(f"  downstream requirements: {impact['downstream_requirements']}")
    print(f"  linked artifacts:        {impact['linked_artifacts']}")
    for rid, delta in sorted(impact["risk_delta"].items(),
                             key=lambda kv: -abs(kv[1])):
        print(f"  risk delta {rid}: {delta:+.4f}")

    print("\n" + "=" * 62)
    print("5. INTERFACE ANOMALY DETECTION (simulated 1553 bus telemetry)")
    print("=" * 62)
    rng = np.random.default_rng(7)
    features = ["frame_rate_hz", "bus_voltage_v", "msg_latency_ms", "error_count"]
    nominal = np.column_stack([
        rng.normal(10.0, 0.05, 500),
        rng.normal(120.0, 0.8, 500),
        rng.normal(2.0, 0.15, 500),
        rng.poisson(0.2, 500).astype(float),
    ])
    det = InterfaceAnomalyDetector(contamination=0.02).fit(nominal, features)
    live = nominal[:100].copy()
    live[42] = [10.0, 96.5, 2.1, 0.0]    # bus undervoltage
    live[77] = [6.1, 120.2, 9.8, 14.0]   # frame drop + latency spike
    for a in det.detect(live):
        print(f"  sample {a['index']:3d}: worst={a['worst_feature']} "
              f"(z={a['z_score']}), score={a['score']}")


if __name__ == "__main__":
    main()
