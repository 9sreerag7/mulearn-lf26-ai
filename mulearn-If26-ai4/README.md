
# API-Powered Travel Intelligence Tool

## Overview
A Python-based travel information tool that uses the REST Countries API to retrieve useful information about countries.

## Features
- Fetches country information using a public REST API.
- Displays capital and currency.
- Retrieves population and languages.
- Displays region and subregion.
- Identifies neighbouring countries by name.
- Handles invalid country names and network failures.
- Handles missing country information.
- Stores API configuration separately.
- Generates and saves country summaries as text files.

## Technologies Used
- Python 3
- Requests
- REST Countries API
- JSON
- File Handling

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

## How to Run

1. Make sure Python 3 is installed.
2. Keep config.json and travel_intelligence.py in the same folder.
3. Open the terminal in the project folder.
4. Run:

```bash
python travel_intelligence.py
```

5. Enter a country name when prompted.
6. View the country information in the terminal.
7. Find the saved summary in the sample_outputs folder.

## Project Structure

- `travel_intelligence.py` – Main Python program.
- `config.json` – API configuration.
- `requirements.txt` – Required Python package.
- `sample_outputs/` – Generated country summaries.
- `obstacle_log.md` – Challenges and solutions.