"""Interface anomaly detection.

Implements the Phase-1 pattern selected in the MBIB-IP study ("Best AI
patterns from 30 ASE techniques"): Isolation Forest over interface/telemetry
parameters — unsupervised, no labeled failures needed, interpretable via
per-feature deviation, suited to boundary-drift monitoring on deep-space
missions (Mars Express case study).
"""
from __future__ import annotations

import numpy as np
from sklearn.ensemble import IsolationForest


class InterfaceAnomalyDetector:
    def __init__(self, contamination: float = 0.02, random_state: int = 42):
        self.model = IsolationForest(contamination=contamination,
                                     random_state=random_state)
        self._mean: np.ndarray | None = None
        self._std: np.ndarray | None = None
        self.feature_names: list[str] = []

    def fit(self, X: np.ndarray, feature_names: list[str] | None = None):
        X = np.asarray(X, dtype=float)
        self.feature_names = feature_names or [f"f{i}" for i in range(X.shape[1])]
        self._mean = X.mean(axis=0)
        self._std = X.std(axis=0) + 1e-12
        self.model.fit(X)
        return self

    def detect(self, X: np.ndarray) -> list[dict]:
        """Return one record per anomalous sample with the most deviant
        interface parameter (interpretability requirement from the study)."""
        X = np.asarray(X, dtype=float)
        labels = self.model.predict(X)          # -1 = anomaly
        scores = self.model.decision_function(X)
        z = np.abs((X - self._mean) / self._std)
        results = []
        for i in np.where(labels == -1)[0]:
            j = int(np.argmax(z[i]))
            results.append({
                "index": int(i),
                "score": round(float(scores[i]), 4),
                "worst_feature": self.feature_names[j],
                "z_score": round(float(z[i, j]), 2),
            })
        return sorted(results, key=lambda r: r["score"])
