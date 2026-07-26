# skills/desktop_agent.py

import os
import pyautogui
import subprocess


def open_downloads():

    downloads = os.path.join(
        os.path.expanduser("~"),
        "Downloads"
    )

    os.startfile(downloads)

    return "Opening Downloads"


def open_documents():

    docs = os.path.join(
        os.path.expanduser("~"),
        "Documents"
    )

    os.startfile(docs)

    return "Opening Documents"


def open_desktop():

    desktop = os.path.join(
        os.path.expanduser("~"),
        "Desktop"
    )

    os.startfile(desktop)

    return "Opening Desktop"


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


def undo():

    pyautogui.hotkey(
        "ctrl",
        "z"
    )

    return "Undo"


def save():

    pyautogui.hotkey(
        "ctrl",
        "s"
    )

    return "Saved"


def screenshot():

    file_name = "jarvis_screenshot.png"

    img = pyautogui.screenshot()

    img.save(file_name)

    return f"Screenshot saved as {file_name}"


def press_enter():

    pyautogui.press("enter")

    return "Pressed Enter"


def press_escape():

    pyautogui.press("esc")

    return "Pressed Escape"