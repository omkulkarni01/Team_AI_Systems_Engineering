"""SSDT - Statistical-Semantic Digital Thread (research prototype).

Implements the core ideas from the SSDT technical proposal:
- Requirement quality analysis (semantic ambiguity detection)
- Automated traceability link recovery (semantic similarity)
- Bayesian requirement risk propagation ("what-if" intervention reasoning)
- Interface anomaly detection (Isolation Forest, per MBIB-IP pattern study)
- Digital thread with change impact analysis
"""
from .quality import RequirementQualityAnalyzer
from .traceability import TraceabilityRecovery
from .risk_engine import BayesianRiskEngine
from .anomaly import InterfaceAnomalyDetector
from .digital_thread import DigitalThread

__version__ = "0.1.0"
__all__ = [
    "RequirementQualityAnalyzer",
    "TraceabilityRecovery",
    "BayesianRiskEngine",
    "InterfaceAnomalyDetector",
    "DigitalThread",
]
