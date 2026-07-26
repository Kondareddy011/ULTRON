# router/vision_router.py

# router/vision_router.py

VISION_WORDS = [

    "click",

    "click on",

    "click the",

    "find button",

    "find icon",

    "locate button",

    "locate icon",

    "identify button",

    "identify icon"
]


def requires_vision(text):

    text = text.lower()

    return any(
        word in text
        for word in VISION_WORDS
    )

