"""CLI for transaction anomaly detector."""

import json
import sys

from analyzer import analyze_transactions, load_transactions


def main():
    """Main entry point."""
    if len(sys.argv) < 3 or sys.argv[1] != "analyze":
        print("Usage: python -m src.cli analyze --input <file>")
        sys.exit(1)

    if sys.argv[2] != "--input":
        print("Usage: python -m src.cli analyze --input <file>")
        sys.exit(1)

    filepath = sys.argv[3]

    try:
        transactions = load_transactions(filepath)
        results = analyze_transactions(transactions)

        print("\nTransaction Anomaly Analysis")
        print("=" * 40)
        print(f"Total transactions: {results['total_transactions']}")
        print(f"Rapid transfers: {len(results['rapid_transfers'])}")
        print(f"Round number amounts: {len(results['round_numbers'])}")

        if "--json" in sys.argv:
            print(json.dumps(results, indent=2))

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
