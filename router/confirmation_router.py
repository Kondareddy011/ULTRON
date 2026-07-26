# router/confirmation_router.py

from brain.pending_actions import *


YES_WORDS = [
    "yes",
    "confirm",
    "okay",
    "do it"
]


def handle_confirmation(text):

    global pending_action

    text = text.lower()

    if pending_action:

        if any(
            word in text
            for word in YES_WORDS
        ):

            action = pending_action

            pending_action = None

            return action()

    return None