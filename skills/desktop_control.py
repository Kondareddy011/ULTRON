# skills/desktop_control.py

import pyautogui


def click():

    pyautogui.click()

    return "Clicked"


def double_click():

    pyautogui.doubleClick()

    return "Double clicked"


def right_click():

    pyautogui.rightClick()

    return "Right clicked"


def scroll_down():

    pyautogui.scroll(
        -800
    )

    return "Scrolling down"


def scroll_up():

    pyautogui.scroll(
        800
    )

    return "Scrolling up"


def select_all():

    pyautogui.hotkey(
        "ctrl",
        "a"
    )

    return "Selected all"


def copy():

    pyautogui.hotkey(
        "ctrl",
        "c"
    )

    return "Copied"


def paste():

    pyautogui.hotkey(
        "ctrl",
        "v"
    )

    return "Pasted"


def press_enter():

    pyautogui.press(
        "enter"
    )

    return "Pressed enter"