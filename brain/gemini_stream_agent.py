# brain/gemini_stream_agent.py

from brain.gemini_ai import (
    ask_jarvis_stream
)

from voice.stream_tts import (
    stream_tts
)


def stream_response(user_text):

    full_response = ""

    buffer = ""

    for chunk in ask_jarvis_stream(
        user_text
    ):

        print(
            chunk,
            end="",
            flush=True
        )

        full_response += chunk

        buffer += chunk

        if any(
            mark in buffer
            for mark in [
                ".",
                "!",
                "?",
                "\n"
            ]
        ):

            stream_tts.add(
                buffer.strip()
            )

            buffer = ""

    if buffer.strip():

        stream_tts.add(
            buffer.strip()
        )

    return full_response