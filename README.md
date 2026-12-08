# Server Report

Reads `servers.json` to summarize server fleet health, identify servers missing an `owner` tag, flag servers running at 80% CPU or higher, and export flagged servers to `report.csv`.

## Requirements
- Python 3.10 or newer (standard library only)

## How to Run
```bash
python3 inventory.py
```
