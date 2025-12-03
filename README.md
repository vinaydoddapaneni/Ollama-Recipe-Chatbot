# BookXpert — Project Summary

This repository contains two small demo tasks that explore simple NLP and assistant functionality around books/recipes.

Projects

- BookXpert_Task1
  - Purpose: name-matching utility (see `name_matcher.py`).
  - Usage: small script for matching / normalizing author or book names.

- BookXpert_Task2
  - Purpose: lightweight recipe/chat assistant demo with an API and a Streamlit UI.
  - Key files: `api.py`, `chatbot_ui.py`, `model_inference.py`, `requirements.txt`, `dataset/recipes.json`.

Quick start

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

2. Install Task2 dependencies (if you plan to run the UI/API):

```powershell
pip install -r BookXpert_Task2\requirements.txt
```

3. Run Task2 API (if present):

```powershell
uvicorn BookXpert_Task2.api:app --reload --port 8000
```

4. Run Task2 UI:

```powershell
streamlit run BookXpert_Task2\chatbot_ui.py
```

Notes

- See each subfolder for more details: `BookXpert_Task1` and `BookXpert_Task2` each contain their own README and source files.
- If you want pinned dependency versions, let me know and I can add them to `BookXpert_Task2/requirements.txt`.
