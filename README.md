# Multilingual Automated Medical Triage Classifier — Prototype

A two-day educational prototype demonstrating multilingual symptom phrase matching (Armenian, Russian, English), illustrative SNOMED CT concept mapping, transparent rule-based prioritization, a booking gate, and a simulated staff alert queue.

> **Safety notice:** This is not a medical device, diagnosis, validated triage protocol, or substitute for professional care. Do not use it to make real patient-care decisions. If a person may be experiencing an emergency, contact local emergency services immediately. Rules and terminology mappings are illustrative and require clinical and terminology expert validation before any real use.

## Run on macOS

```bash
cd medical-triage-prototype
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. Interactive API documentation: http://127.0.0.1:8000/docs.

## Run tests

In another terminal, with the virtual environment activated:

```bash
pytest -q
```

## Endpoints

- `GET /` — browser demo UI
- `GET /health` — health check
- `POST /triage` — analyze symptom text
- `GET /alerts` — inspect simulated staff notification queue

Example request:

```bash
curl -X POST http://127.0.0.1:8000/triage \
  -H 'Content-Type: application/json' \
  -d '{"symptoms":"I have severe chest pain and difficulty breathing", "age":45}'
```

## Prototype limitations

- Phrase/regex matching only; no transformer model or clinical NLP.
- Language detection is script-based and may fail for transliteration or mixed-language text.
- Negation handling is deliberately simple and can miss context.
- The priority rules are demonstration rules, not a validated clinical scale.
- The alert queue is in-memory and simulated; it sends no real notifications.
- SNOMED CT IDs are illustrative mapping references. Verify concepts and licensing against an authorized SNOMED CT release.
- No real patient data should be entered.
