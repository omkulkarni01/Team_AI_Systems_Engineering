from ssdt import TraceabilityRecovery

REQS = {
    "REQ-A": "The battery pack mass shall not exceed 240 kg.",
    "REQ-B": "The antenna shall support 2 Mbps downlink data rate.",
    "REQ-C": "The coffee machine shall brew espresso in 30 seconds.",
}
ARTS = {
    "DES-BAT": "Design: lithium-ion battery pack 232 kg with enclosure.",
    "DES-ANT": "Design: high gain antenna achieving 2 Mbps downlink.",
}


def test_correct_links_recovered():
    links = TraceabilityRecovery(threshold=0.15).recover_links(REQS, ARTS)
    pairs = {(l.req_id, l.artifact_id) for l in links}
    assert ("REQ-A", "DES-BAT") in pairs
    assert ("REQ-B", "DES-ANT") in pairs
    assert ("REQ-C", "DES-BAT") not in pairs


def test_orphan_detection():
    orphans = TraceabilityRecovery(threshold=0.15).find_orphans(REQS, ARTS)
    assert orphans["orphan_requirements"] == ["REQ-C"]


def test_links_sorted_by_confidence():
    links = TraceabilityRecovery(threshold=0.05).recover_links(REQS, ARTS)
    confs = [l.confidence for l in links]
    assert confs == sorted(confs, reverse=True)
