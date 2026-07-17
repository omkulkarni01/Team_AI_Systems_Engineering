import pytest
from ssdt import BayesianRiskEngine


def build():
    e = BayesianRiskEngine()
    e.add_requirement("A", 0.1)
    e.add_requirement("B", 0.05)
    e.add_requirement("C", 0.02)
    e.add_dependency("A", "B", 0.5)
    e.add_dependency("B", "C", 0.5)
    return e


def test_propagation_increases_downstream_risk():
    post = build().propagate()
    assert post["A"] == pytest.approx(0.1)
    assert post["B"] > 0.05 and post["C"] > 0.02


def test_intervention_do_operator():
    delta = build().what_if("A", 1.0)
    assert delta["A"] > 0 and delta["B"] > 0 and delta["C"] > 0
    assert delta["B"] >= delta["C"]  # attenuates with distance


def test_cycle_rejected():
    e = build()
    with pytest.raises(ValueError):
        e.add_dependency("C", "A", 0.5)


def test_probability_bounds():
    e = BayesianRiskEngine()
    with pytest.raises(ValueError):
        e.add_requirement("X", 1.5)
