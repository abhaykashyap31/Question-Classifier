# Question Classifier

This project classifies user questions into three categories:
- factual
- opinion
- math

It provides both:
1. CLI script (`classify_and_respond.py`)
2. FastAPI server (`api_server.py`)

## Setup
```bash
pip install -r requirements.txt
```

## Run CLI
```bash
python classify_and_respond.py
```

## Run API
```bash
uvicorn api_server:app --reload
```
