# voice/command_processor.py

from voice.wakeword import (
    contains_wake_word
)

from router.action_router import (
    router
)


def process_text(text):

    if not contains_wake_word(
        text
    ):

        return None

    text = (
        text
        .replace(
            "jarvis",
            ""
        )
        .strip()
    )

    result = router.execute(
        text
    )

    return result