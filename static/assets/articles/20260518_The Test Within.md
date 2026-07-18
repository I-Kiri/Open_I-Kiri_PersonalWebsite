# Market Pulse (Tamriel Trade Centre)

A prefect‑based scraper that periodically fetches item listings from Tamriel Trade Centre (TTC), processes them, and stores them in JSON files and a PostgreSQL database.

## Installation

1. Clone or download the repository
2. Navigate to the project directory
3. Ensure you have Python 3 installed
4. Install all the required packages (requirements.txt):
```bash
pip install prefect==3.6.24 pandas==2.3.3 selenium==4.41.0 webdriver_manager==4.0.2 sqlalchemy==2.0.48 psycopg2-binary==2.9.11
```

**The code uses webdriver-manager to automatically download and manage ChromeDriver. No manual setup required.**


## Usage

### Start the Prefect server

Prefect requires a server to run flows with scheduling. Start the server:

```bash
prefect server start
```

This will start the Prefect server and UI on http://127.0.0.1:4200 by default. You can stop it later with Ctrl+C.

**If you start the server first time: after the server is running, set the Prefect API URL:**

```bash
prefect config set PREFECT_API_URL=http://127.0.0.1:4200/api
```

### Start the flow

Run by schedule (execute once after the server start):

```bash
python entry_point.py
```

### Viewing the Prefect UI

Open http://127.0.0.1:4200 (by deeault) in your browser. You can see runs, logs, and manage deployments.


## Features

- Automated scraping using Selenium (headless Chrome) with retry logic.
- Data processing – extracts and cleans raw HTML data.
- JSON storage – saves each run’s data with a timestamp in .json files.
- PostgreSQL loading – stores data in fact table, handling price conversions, timestamps, and item ID mapping (scd2 table).
- Prefect orchestration – the main flow is scheduled to run every periodically, with task retries, logging, and flow‑level error handling.
- Logging – rotating file logs and console output for each run.

### Project Structure

```plain
├── entry_point.py          # Main Prefect flow with schedule
├── ttc_get_data.py         # Selenium scraping and data processing
├── ttc_save_data_json.py   # Saving data to JSON files
├── ttc_save_data_db.py     # Saving data to PostgreSQL
├── process_time.py         # Utility to get formatted current time
├── logger.py               # Custom logger with rotating file and console
├── output/                 # Created automatically; contains logs and JSON data
│   ├── logs/               # Rotating log files
│   └── json_data_ttc/      # JSON backups
├── documentation/          # Other project documentation
│   └── marketpulsedbs.txt  
└── README.md
```

---

### You can see results at the directory 'output/' inside the project:
- graphs_ttc/ -> TTC records graphs recreated on date;
- json_data_ttc/ -> additionally saved data in .json files;
- logs/ -> process logs.
