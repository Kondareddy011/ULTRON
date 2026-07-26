# brain/vision_agent.py

from google import genai

from PIL import Image

from config import (
    GEMINI_API_KEY
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)


def analyze_screen(
    image_path,
    task
):

    image = Image.open(
        image_path
    )

    response = (
        client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                image,
                f"""
Analyze the screen.

Task:

{task}

Return:

1. What is visible.
2. What should be clicked.
3. Approximate coordinates.
"""
            ]
        )
    )

    return response.text