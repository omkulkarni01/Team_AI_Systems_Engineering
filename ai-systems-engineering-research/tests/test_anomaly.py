import numpy as np
from ssdt import InterfaceAnomalyDetector


def test_detects_injected_anomaly():
    rng = np.random.default_rng(0)
    nominal = rng.normal(0, 1, size=(400, 3))
    det = InterfaceAnomalyDetector(contamination=0.02).fit(
        nominal, ["a", "b", "c"])
    live = nominal[:50].copy()
    live[10] = [12.0, 0.1, -0.2]
    hits = det.detect(live)
    assert any(h["index"] == 10 and h["worst_feature"] == "a" for h in hits)


def test_clean_data_mostly_clean():
    rng = np.random.default_rng(1)
    nominal = rng.normal(0, 1, size=(400, 3))
    det = InterfaceAnomalyDetector(contamination=0.01).fit(nominal)
    assert len(det.detect(nominal[:100])) <= 5
