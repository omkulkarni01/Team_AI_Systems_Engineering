"""Automated traceability link recovery.

Prototype of the HGNNLink concept from the SSDT proposal: recovers candidate
requirement -> design-artifact links from semantic similarity. Production
target is an LLM-embedding + heterogeneous-GNN pipeline; this prototype uses
TF-IDF + cosine similarity so it runs anywhere and stays interpretable.
"""
from __future__ import annotations

from dataclasses import dataclass

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass(frozen=True)
class TraceLink:
    req_id: str
    artifact_id: str
    confidence: float


class TraceabilityRecovery:
    def __init__(self, threshold: float = 0.15):
        self.threshold = threshold
        self._vectorizer = TfidfVectorizer(stop_words="english",
                                           ngram_range=(1, 2), sublinear_tf=True)

    def recover_links(self, requirements: dict[str, str],
                      artifacts: dict[str, str]) -> list[TraceLink]:
        """Return candidate links ranked by confidence."""
        req_ids, req_texts = zip(*requirements.items())
        art_ids, art_texts = zip(*artifacts.items())
        matrix = self._vectorizer.fit_transform(list(req_texts) + list(art_texts))
        sims = cosine_similarity(matrix[: len(req_ids)], matrix[len(req_ids):])

        links = [
            TraceLink(req_ids[i], art_ids[j], round(float(sims[i, j]), 4))
            for i in range(len(req_ids))
            for j in range(len(art_ids))
            if sims[i, j] >= self.threshold
        ]
        return sorted(links, key=lambda l: l.confidence, reverse=True)

    def find_orphans(self, requirements: dict[str, str],
                     artifacts: dict[str, str]) -> dict[str, list[str]]:
        """Requirements with no artifact coverage, and artifacts with no
        requirement — the certification 'verification gap'."""
        links = self.recover_links(requirements, artifacts)
        traced_reqs = {l.req_id for l in links}
        traced_arts = {l.artifact_id for l in links}
        return {
            "orphan_requirements": sorted(set(requirements) - traced_reqs),
            "unjustified_artifacts": sorted(set(artifacts) - traced_arts),
        }
