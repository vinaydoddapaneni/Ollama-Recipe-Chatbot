# BookXpert Task 2

**Project:** BookXpert_Task2 — lightweight recipe/chat assistant demo

## Overview

This folder contains a small demo project that provides a model-backed chatbot and an API for querying a local dataset of recipes. It includes a simple UI, an API entrypoint, and a model inference helper.

## Files

- `api.py`: API server exposing endpoints the UI or clients can call.
- `chatbot_ui.py`: Frontend script (commonly run with Streamlit) that provides an interactive chat interface.
- `model_inference.py`: Helper functions that run model inference or perform prompt handling and data lookup.
- `requirements.txt`: Python dependencies for the project.
- `dataset/recipes.json`: Local dataset used by the assistant for recipe lookup and examples.

## Setup

1. Create and activate a virtual environment (recommended):

```
python -m venv .venv
.venv\Scripts\activate
```

2. Install dependencies:

```
pip install -r requirements.txt
```

## Running

- Start the API server (if `api.py` exposes a FastAPI app named `app`):

```
uvicorn api:app --reload --port 8000
```

- Start the UI (Streamlit):

```
streamlit run chatbot_ui.py
```

The UI should call the API endpoints or directly use `model_inference.py` depending on configuration.

## Dataset

The dataset is located at `dataset/recipes.json`. The model or API may use these entries for retrieval-augmented generation or for answering recipe-related queries.

## Development notes

- `model_inference.py` contains the model-call logic — adjust model paths, tokens, or API keys there.
- If the project uses environment variables (API keys, model URLs), create a `.env` and load them using your preferred method.
- Use the provided `requirements.txt` to reproduce the environment; update it when adding packages.

## Troubleshooting

- If imports fail, ensure your virtual environment is activated and `pip install -r requirements.txt` completed successfully.
- If the UI cannot reach the API, verify the API is running and note the port in the `uvicorn` command.

## Contact / Next steps

- To extend: add tests for `model_inference.py`, add CI, or containerize the API with Docker.
