# brain/task_planner.py

from google import genai

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def create_plan(goal):

    prompt = f"""
You are an AI planner.

Convert the user goal into
a list of executable steps.

Goal:

{goal}

Return only steps.
"""

    response = (
        client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )
    )

    return response.text