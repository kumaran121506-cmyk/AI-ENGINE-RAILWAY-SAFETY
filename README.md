# AI Railway Safety System

Simulation prototype for flagging railway risks: overspeed, collision and signal mismatch.

**Stack:** Python, FastAPI, SQLAlchemy, SQLite, scikit-learn, HTML/CSS/JS

## Run (PowerShell)
```
pip install -r backend/requirements.txt
.\run-process.ps1
```
Dashboard: http://localhost:5175. Tests: `cd backend; python -m pytest`

The standalone ML scripts also need pandas and scikit-learn.

## Limitations
The Random Forest model is trained on synthetic, rule-labelled data and is separate from the backend. Not for real railway use.
