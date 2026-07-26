# skills/screen_control.py

import pyautogui


def capture_screen():

    path = "images/current_screen.png"

    screenshot = pyautogui.screenshot()

    screenshot.save(path)

    return path


def click_position(
    x,
    y
):

    pyautogui.moveTo(
        x,
        y,
        duration=0.3
    )

    pyautogui.click()

    return (
        f"Clicked at {x},{y}"
    )