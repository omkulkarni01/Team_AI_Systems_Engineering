"""Requirement quality analysis.

Detects the natural-language weaknesses identified in the legacy-SE research
(ambiguity, unverifiability, compound statements, escape clauses) that lead
to the "semantic gap" documented in the A380/A400M case studies.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

AMBIGUOUS_TERMS = {
    "appropriate", "adequate", "sufficient", "efficient", "user-friendly",
    "fast", "flexible", "robust", "reasonable", "as required", "minimal",
    "maximize", "minimize", "easy", "normal", "state-of-the-art", "etc",
    "tbd", "tba", "to be determined",
}
ESCAPE_CLAUSES = {
    "if possible", "as appropriate", "where feasible", "if necessary",
    "as applicable", "to the extent practical",
}
IMPERATIVES = {"shall", "must"}
WEAK_VERBS = {"should", "may", "might", "could", "will"}


@dataclass
class QualityReport:
    req_id: str
    text: str
    issues: list = field(default_factory=list)
    score: float = 100.0

    @property
    def passed(self) -> bool:
        return self.score >= 70.0


class RequirementQualityAnalyzer:
    """Rule-based quality gate for natural-language requirements."""

    def analyze(self, req_id: str, text: str) -> QualityReport:
        report = QualityReport(req_id=req_id, text=text)
        lower = f" {text.lower()} "

        for term in sorted(AMBIGUOUS_TERMS):
            if re.search(rf"\b{re.escape(term)}\b", lower):
                report.issues.append(("ambiguous_term", term))
        for clause in sorted(ESCAPE_CLAUSES):
            if clause in lower:
                report.issues.append(("escape_clause", clause))

        words = set(re.findall(r"[a-z']+", lower))
        if not words & IMPERATIVES:
            if words & WEAK_VERBS:
                report.issues.append(("weak_imperative",
                                      ", ".join(sorted(words & WEAK_VERBS))))
            else:
                report.issues.append(("no_imperative", "missing 'shall'/'must'"))

        if not re.search(r"\d", text):
            report.issues.append(("not_measurable", "no quantitative criterion"))

        # Compound requirement: multiple 'shall' or coordinating clause chains.
        if len(re.findall(r"\bshall\b", lower)) > 1:
            report.issues.append(("compound", "multiple 'shall' statements"))

        penalties = {"ambiguous_term": 15, "escape_clause": 15,
                     "weak_imperative": 20, "no_imperative": 30,
                     "not_measurable": 10, "compound": 10}
        report.score = max(0.0, 100.0 - sum(penalties[k] for k, _ in report.issues))
        return report

    def analyze_batch(self, requirements: dict[str, str]) -> list[QualityReport]:
        return [self.analyze(rid, txt) for rid, txt in requirements.items()]
