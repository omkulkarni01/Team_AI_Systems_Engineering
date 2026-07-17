"""Bayesian Requirement Risk Engine (BRRE).

Models the requirement set as a dependency DAG and propagates failure
probability through it (noisy-OR belief propagation). Supports the
"intervention reasoning" / what-if analysis described in the SSDT proposal:
the A400M-style hidden dependency becomes an explicit, quantified risk path.
"""
from __future__ import annotations

import networkx as nx


class BayesianRiskEngine:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_requirement(self, req_id: str, base_failure_prob: float) -> None:
        if not 0.0 <= base_failure_prob <= 1.0:
            raise ValueError("base_failure_prob must be in [0, 1]")
        self.graph.add_node(req_id, base=base_failure_prob)

    def add_dependency(self, parent: str, child: str, weight: float = 0.5) -> None:
        """`child` depends on `parent`; if the parent fails, it contributes
        `weight` of its failure probability to the child (noisy-OR)."""
        if not 0.0 <= weight <= 1.0:
            raise ValueError("weight must be in [0, 1]")
        self.graph.add_edge(parent, child, weight=weight)
        if not nx.is_directed_acyclic_graph(self.graph):
            self.graph.remove_edge(parent, child)
            raise ValueError(f"dependency {parent}->{child} creates a cycle")

    def propagate(self, interventions: dict[str, float] | None = None) -> dict[str, float]:
        """Compute posterior failure probability per requirement.

        `interventions` pins nodes to a given failure probability (do-operator),
        e.g. {"REQ-BAT-01": 0.9} asks: what if battery mass likely fails?
        """
        interventions = interventions or {}
        posterior: dict[str, float] = {}
        for node in nx.topological_sort(self.graph):
            if node in interventions:
                posterior[node] = interventions[node]
                continue
            p_ok = 1.0 - self.graph.nodes[node]["base"]
            for parent in self.graph.predecessors(node):
                w = self.graph.edges[parent, node]["weight"]
                p_ok *= 1.0 - w * posterior[parent]
            posterior[node] = round(1.0 - p_ok, 6)
        return posterior

    def what_if(self, req_id: str, failure_prob: float) -> dict[str, float]:
        """Delta in downstream risk if `req_id` is forced to `failure_prob`."""
        baseline = self.propagate()
        scenario = self.propagate({req_id: failure_prob})
        return {
            n: round(scenario[n] - baseline[n], 6)
            for n in baseline
            if abs(scenario[n] - baseline[n]) > 1e-9
        }

    def riskiest(self, top_n: int = 5) -> list[tuple[str, float]]:
        post = self.propagate()
        return sorted(post.items(), key=lambda kv: kv[1], reverse=True)[:top_n]
