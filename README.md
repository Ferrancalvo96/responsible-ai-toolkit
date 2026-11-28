# Responsible AI Toolkit

Educational binary classification fairness audit using synthetic group labels. Computes selection rates, true positive rates, demographic parity and equal opportunity gaps.

## Run
```bash
pip install -r requirements.txt
python model.py
python -m pytest -q
```

Gaps are maximum minus minimum group rates. Undefined rates are null. These metrics do not establish legal compliance or overall fairness.

## Limitations
No confidence intervals, intersectional analysis, causal fairness, model explanations or mitigation yet. Tiny demonstration groups are not representative. Never publish sensitive records.

Independent AI-assisted portfolio prototype inspired by AI ethics coursework.
