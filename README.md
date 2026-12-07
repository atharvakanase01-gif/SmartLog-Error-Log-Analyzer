# SmartLog — Error Log Analyzer

A lightweight Python/Flask dashboard for analyzing application logs, severity distributions and recurring failures.

## Features
- Paste or upload plain-text logs; built-in sample
- Severity classification with regular expressions (DEBUG, INFO, WARNING, ERROR, CRITICAL, UNKNOWN)
- Responsive observability dashboard, dark and light themes, severity donut chart, recurring errors, searchable explorer and CSV export
- JSON REST endpoint and unit tests

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```
Open http://127.0.0.1:5000 and click Load demo data to analyze the built-in sample.

On Linux/macOS use `.venv/bin/python` instead.

## Tests
```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## API
POST `/api/analyze` with JSON `{"text":"ERROR Database timeout"}`. Returns totals, severity counts, failure rate, top recurring errors and log records.

## Scope and limitations
One nonempty line is one entry; first recognized severity word is used. Exact matching groups recurring errors. Multiline stack traces and structured JSON are not specially parsed. Request size is capped at 2 MB; explorer and CSV include first 1,000 records, while aggregate counts cover all entries. Logs are processed in memory without database storage. Do not upload confidential logs to a public deployment. The built-in Flask server is intended for local development.

## Author
Atharva Kanase — Python / Backend portfolio project.
