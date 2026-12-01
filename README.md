# Flask sample app with GitHub Actions CI

## Run locally
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then try:
```bash
curl localhost:5000/health
curl -X POST localhost:5000/tasks -H "Content-Type: application/json" -d '{"title": "first task"}'
curl localhost:5000/tasks
```

## Run tests and lint
```bash
flake8 .
pytest -v
```

## CI
`.github/workflows/ci.yml` runs flake8 and pytest on every push and pull request to `main`.
