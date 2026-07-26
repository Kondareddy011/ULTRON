# brain/task_executor.py

from skills.browser_instance import (
    browser
)


def execute_plan(plan):

    results = []

    lines = plan.split("\n")

    for step in lines:

        step = step.strip()

        if not step:
            continue

        results.append(
            f"Executing: {step}"
        )

    return results