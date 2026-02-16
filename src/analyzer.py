"""Anomaly detection for blockchain transactions."""

import csv
import json
from typing import Any


def load_transactions(filepath: str) -> list[dict]:
    """Load transactions from CSV or JSON."""
    transactions = []

    if filepath.endswith(".csv"):
        with open(filepath, "r") as f:
            reader = csv.DictReader(f)
            transactions = list(reader)
    elif filepath.endswith(".json"):
        with open(filepath, "r") as f:
            transactions = json.load(f)

    return transactions


def detect_rapid_transfers(
    transactions: list[dict], threshold_seconds: int = 60
) -> list[dict]:
    """Detect transactions from same sender within threshold."""
    findings = []
    sender_txs = {}

    for tx in transactions:
        sender = tx.get("from", tx.get("sender"))
        timestamp = int(tx.get("timestamp", 0))

        if sender not in sender_txs:
            sender_txs[sender] = []

        for prev_ts in sender_txs[sender]:
            if timestamp - prev_ts < threshold_seconds:
                findings.append(
                    {
                        "type": "rapid_transfer",
                        "sender": sender,
                        "timestamp": timestamp,
                    }
                )

        sender_txs[sender].append(timestamp)

    return findings


def detect_round_numbers(transactions: list[dict]) -> list[dict]:
    """Detect transfers with round-number amounts."""
    findings = []

    for tx in transactions:
        amount = float(tx.get("value", 0))
        if amount > 0 and amount % 1 == 0:
            findings.append(
                {
                    "type": "round_number",
                    "from": tx.get("from"),
                    "amount": amount,
                }
            )

    return findings


def analyze_transactions(transactions: list[dict]) -> dict[str, Any]:
    """Run all anomaly detection."""
    return {
        "total_transactions": len(transactions),
        "rapid_transfers": detect_rapid_transfers(transactions),
        "round_numbers": detect_round_numbers(transactions),
    }
