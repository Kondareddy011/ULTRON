# brain/agent_loop.py

from router.action_router import (
    router
)

from brain.gemini_stream_agent import (
    stream_response
)

from brain.memory import (
    save_memory
)


def process_command(text):

    action = router.execute(
        text
    )

    if action:

        return action

    response = stream_response(
        text
    )

    save_memory(
        text,
        response
    )

    return response