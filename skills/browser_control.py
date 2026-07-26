# skills/browser_control.py

import webbrowser
import pyautogui

from urllib.parse import quote


def open_youtube():

    webbrowser.open(
        "https://youtube.com"
    )

    return "Opening YouTube"


def open_google():

    webbrowser.open(
        "https://google.com"
    )

    return "Opening Google"


def search_google(query):

    webbrowser.open(
        "https://www.google.com/search?q="
        + quote(query)
    )

    return (
        f"Searching Google for {query}"
    )


def search_youtube(query):

    webbrowser.open(
        "https://www.youtube.com/results?search_query="
        + quote(query)
    )

    return (
        f"Searching YouTube for {query}"
    )


def play_song(song):

    webbrowser.open(
        "https://www.youtube.com/results?search_query="
        + quote(song)
    )

    return (
        f"Searching and playing {song}"
    )

def close_tab():

    pyautogui.hotkey(
        "ctrl",
        "w"
    )

    return "Closing current tab"
def open_facebook():

    webbrowser.open(
        "https://facebook.com"
    )

    return "Opening Facebook"