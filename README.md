# Clinical Text Extractor

Extract structured clinical data (medications, doses, routes, adverse reactions, patient age) from free-text using an LLM with schema validation.

## Why

Clinical notes, discharge summaries, and drug labels are written as unstructured prose. Downstream tools — safety checks, analytics, EHR integration — need typed fields, not paragraphs. This project turns messy clinical text into a predictable JSON shape you can rely on.

## What it does

1. Defines a Pydantic schema (`ClinicalExtract`) for the fields you care about.
2. Sends free-text to `gpt-4o-mini` via [instructor](https://github.com/jxnl/instructor), which validates the response against that schema and auto-retries on parse failures.
3. Supports three input sources:
   - Built-in demo note
   - Local `.txt` file
   - Real FDA drug label text from [openFDA](https://open.fda.gov/) (no API key, no PHI)

## Example input / output

**Input** (`notes.txt`):

```
A 67-year-old male was given 50 mg of oral metoprolol and 500 mg IV vancomycin,
after which he developed moderate dizziness and mild nausea.
```

**Output**:

```json
{
  "medications": [
    { "name": "metoprolol", "dose": "50 mg", "route": "oral" },
    { "name": "vancomycin", "dose": "500 mg", "route": "IV" }
  ],
  "adverse_reactions": ["moderate dizziness", "mild nausea"],
  "patient_age": 67
}
```

## How to run

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your OPENAI_API_KEY
```

```bash
python extractor.py                          # demo note
python extractor.py notes.txt out.json       # local file → JSON
python extractor.py --fda metoprolol out.json  # openFDA label → JSON
```

## Design decision

Used **instructor + Pydantic** so every LLM response is validated against the schema and auto-retried until well-formed — no hand-parsing fragile JSON strings.
