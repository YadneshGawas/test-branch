# CodeGuard Two-Dependency Test Repo

A deliberately small Python repository for testing dependency discovery and scanning.

## Direct dependencies

This project declares exactly two direct dependencies:

- `requests==2.32.3`
- `python-dotenv==1.0.1`

Their transitive dependencies may also be discovered by a resolver.

## Run

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/app.py
```

The app does not make a network request; it only demonstrates imports.
