# brain/local_llm.py

import requests

from config import (
    OLLAMA_MODEL
)


def ask_local_llm(prompt):

    try:

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        return (
            response.json()
            ["response"]
        )

    except Exception as e:

        return (
            "Local AI unavailable."
        )