# brain/gemini_ai.py

from google import genai

from config import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)

from brain.context import (
    build_context
)

from brain.local_llm import (
    ask_local_llm
)

client = genai.Client(
    api_key=GEMINI_API_KEY
)

SYSTEM_PROMPT = """
You are JARVIS.

Rules:

- Reply in same language as user.
- Keep answers under 30 words.
- Be direct.
- Never switch languages unexpectedly.
- English → English.
- Telugu → Telugu.
- Mixed → Mixed naturally.
- Keep responses short.
- Be accurate.
- Answer in one short sentence.
- Be direct.
- Never use more than 30 words unless asked.
- Reply in same language as user.
"""


def ask_jarvis_stream(
    user_text
):

    context = build_context()

    prompt = f"""
{SYSTEM_PROMPT}

Previous Context:

{context}

Current User:

{user_text}
"""

    try:

        response = (
            client.models
            .generate_content_stream(
                model=GEMINI_MODEL,
                contents=prompt
            )
        )

        for chunk in response:

            if chunk.text:

                yield chunk.text

    except Exception:

        local_answer = (
            ask_local_llm(
                prompt
            )
        )

        yield local_answer