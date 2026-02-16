# Transaction Anomaly Detector

Detect unusual patterns in blockchain transactions on testnet.

## Purpose

Analyzes cryptocurrency transactions for anomalies like rapid transfers, round-number patterns, and timing irregularities. Designed for testnet data to help security analysts identify potential wash trading or exploitation patterns.

## Features

- Transaction data loading from testnet
- Rapid transfer detection
- Round-number pattern analysis
- Timing anomaly detection
- CSV/JSON report generation

## Usage

```bash
python -m src.cli analyze --input data/transactions.csv
```

## Testing

```bash
pytest tests/ -v
```

## Security

- Uses Ethereum testnet (Sepolia/Goerli) only
- No real funds involved
- Synthetic test data for development

## License

MIT
