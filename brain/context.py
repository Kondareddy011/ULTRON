# brain/context.py

from brain.memory import (
    get_memory
)


def build_context():

    rows = get_memory()

    context = ""

    for user, assistant in rows:

        context += (
            f"User: {user}\n"
            f"Assistant: {assistant}\n"
        )

    return context