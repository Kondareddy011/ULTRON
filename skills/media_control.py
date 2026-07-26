# skills/media_control.py

import pyautogui


def play_pause():

    pyautogui.press(
        "playpause"
    )

    return "Toggling media"


def next_track():

    pyautogui.press(
        "nexttrack"
    )

    return "Next track"


def previous_track():

    pyautogui.press(
        "prevtrack"
    )

    return "Previous track"


def volume_up():

    pyautogui.press(
        "volumeup"
    )

    return "Volume increased"


def volume_down():

    pyautogui.press(
        "volumedown"
    )

    return "Volume decreased"


def mute():

    pyautogui.press(
        "volumemute"
    )

    return "Audio muted"