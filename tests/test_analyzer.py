"""Tests for transaction analyzer."""

from analyzer import detect_rapid_transfers, detect_round_numbers


def test_detect_rapid_transfers():
    """Test rapid transfer detection."""
    txs = [
        {"from": "0x123", "timestamp": 1000, "value": "1"},
        {"from": "0x123", "timestamp": 1050, "value": "1"},
    ]
    findings = detect_rapid_transfers(txs, threshold_seconds=60)
    assert len(findings) > 0


def test_detect_round_numbers():
    """Test round number detection."""
    txs = [
        {"from": "0x123", "value": "100"},
        {"from": "0x456", "value": "1.5"},
    ]
    findings = detect_round_numbers(txs)
    assert len(findings) == 1
