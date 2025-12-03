from fastapi import FastAPI
import requests
import json

app = FastAPI()

@app.post("/chat")
def chat(payload: dict):
    ingredients = payload.get("ingredients", "")

    url = "http://localhost:11434/api/generate"

    try:
        # STREAMING request to Ollama
        with requests.post(
            url,
            json={"model": "recipesbot", "prompt": ingredients},
            stream=True,
        ) as r:

            r.raise_for_status()

            full_response = ""

            # Read each streamed line
            for line in r.iter_lines():
                if line:
                    data = json.loads(line.decode("utf-8"))
                    full_response += data.get("response", "")

            return {"recipe": full_response}

    except Exception as e:
        return {"error": str(e)}
