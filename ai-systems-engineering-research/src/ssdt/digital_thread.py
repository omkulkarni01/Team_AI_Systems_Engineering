"""Digital thread facade: ties quality, traceability and risk together and
answers the question legacy toolchains cannot: *if this requirement changes,
what exactly is impacted and how does system risk move?*
"""
from __future__ import annotations

import networkx as nx

from .quality import RequirementQualityAnalyzer
from .risk_engine import BayesianRiskEngine
from .traceability import TraceabilityRecovery


class DigitalThread:
    def __init__(self, requirements: dict[str, str], artifacts: dict[str, str],
                 link_threshold: float = 0.15):
        self.requirements = requirements
        self.artifacts = artifacts
        self.quality = RequirementQualityAnalyzer()
        self.tracer = TraceabilityRecovery(threshold=link_threshold)
        self.risk = BayesianRiskEngine()
        self.links = self.tracer.recover_links(requirements, artifacts)

    def register_risk(self, base_probs: dict[str, float],
                      dependencies: list[tuple[str, str, float]]) -> None:
        for rid, p in base_probs.items():
            self.risk.add_requirement(rid, p)
        for parent, child, w in dependencies:
            self.risk.add_dependency(parent, child, w)

    def change_impact(self, req_id: str, failure_prob: float = 0.9) -> dict:
        """Full impact report for a proposed change to `req_id`."""
        downstream = (sorted(nx.descendants(self.risk.graph, req_id))
                      if req_id in self.risk.graph else [])
        return {
            "requirement": req_id,
            "downstream_requirements": downstream,
            "linked_artifacts": sorted(l.artifact_id for l in self.links
                                       if l.req_id == req_id),
            "risk_delta": self.risk.what_if(req_id, failure_prob),
        }

    def health_report(self) -> dict:
        reports = self.quality.analyze_batch(self.requirements)
        orphans = self.tracer.find_orphans(self.requirements, self.artifacts)
        return {
            "n_requirements": len(self.requirements),
            "n_artifacts": len(self.artifacts),
            "n_trace_links": len(self.links),
            "quality_failures": [r.req_id for r in reports if not r.passed],
            "mean_quality_score": round(
                sum(r.score for r in reports) / len(reports), 1),
            **orphans,
        }
