# router/goal_router.py

GOAL_WORDS = [

    "search",

    "find",

    "research",

    "apply",

    "summarize",

    "download"
]


def is_goal(text):

    text = text.lower()

    return any(
        word in text
        for word in GOAL_WORDS
    )