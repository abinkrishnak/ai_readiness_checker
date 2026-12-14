# AI Governance Readiness Checker (prototype)

A first-pass gap check of an AI setup against areas of ISO/IEC 42001, using made-up data.

**Not an audit, not certification, not legal advice.** The questions are written in plain words for this prototype and are not the text of the standard. The area pointers are approximate and need checking by a qualified consultant against a licensed copy.

## What it does
1. A company describes its AI setup and answers 20 control questions.
2. Fixed rules mark each one Covered, Partial or Missing. "Yes" without named evidence is only Partial.
3. Gaps are ordered High, Medium or Low. Core checks rank higher, especially when people or personal data are involved.
4. A consultant reviews, changes (with a note) and downloads the report.

No LLM, no database, no outside API calls from the app code. If you run it on a hosted service, what you type is sent to that host, so use made-up data only.

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Test
    pip install pytest
    python -m pytest -q

The tests check that the rules behave as written. They do **not** show that the results match an expert's judgement.

## Limits and next steps
- Questions and priority rules need expert review.
- Evidence is only named, not read or verified.
- One AI system per assessment. No login, storage or access control.
- Later: read dummy documents with an LLM (quote required, human confirms), add MAS and India question packs.
