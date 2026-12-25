# CSV Cleaner

A desktop application to load, clean, sort and export CSV files.

## Requirements

- Python 3.10 or higher

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Features

1. **File selector:** browse for and select a CSV file
2. **Preview table:** show the first rows of the raw data
3. **Cleaning options:**
   - Remove duplicates
   - Fill missing values with a placeholder (`N/A`)
   - Standardize text formatting (lowercase, trim spaces)
4. **Export button:** save the cleaned CSV to a location of your choice
