# voice/wakeword.py

WAKE_WORD = "jarvis"


def contains_wake_word(text):

    if not text:
        return False

    return WAKE_WORD in text.lower()


def remove_wake_word(text):

    wake_words = [

        "jarvis",
        "jervis",
        "jarvice",
        "service",
        "nerves"
    ]

    text = text.lower().strip()

    for wake in wake_words:

        if text.startswith(wake):

            return text[len(wake):].strip()

    return text