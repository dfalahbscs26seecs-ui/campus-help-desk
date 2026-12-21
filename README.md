# Campus Computer Lab Help Desk (CS-117)

A simple open-ended lab project for managing computer lab support using fictional data only.

## Contents
- `index.html` & `style.css`: Help desk web page with reporting instructions.
- `devices_raw.csv` & `devices_clean.csv`: Raw and cleaned device inventory records.
- `helpdesk.db` & `queries.sql`: SQLite database and three SQL queries for lab staff.
- `backup_estimator.py`: Python tool to estimate backup size and transfer time.
- `report.md`: Design decisions, screenshots, test cases, and cloud/VM plan.

## How to Run
- Web page: `python -m http.server 8000` then open `http://localhost:8000`
- Backup estimator: `python backup_estimator.py`