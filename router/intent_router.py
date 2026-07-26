# router/intent_router.py

from skills.app_control import *

from skills.browser_control import *

from skills.desktop_control import *

from skills.media_control import *

from skills.system_control import *

from skills.desktop_agent import *

from skills.browser_instance import (
    browser
)
def route(text):

    text = text.lower().strip()

    # =================================
    # APPLICATIONS
    # =================================

    if "open chrome" in text:

        return open_chrome()

    if "open notepad" in text:

        return open_notepad()

    if "open calculator" in text:

        return open_calculator()

    if "open cmd" in text:

        return open_cmd()

    if "open vscode" in text:

        return open_vscode()

    # =================================
    # SYSTEM
    # =================================

    if "shutdown" in text:

        return shutdown_pc()

    if "restart" in text:

        return restart_pc()

    if "cpu usage" in text:

        return cpu_usage()

    if "ram usage" in text:

        return ram_usage()

    if "battery" in text:

        return battery_status()

    # =================================
    # MEDIA
    # =================================

    if "pause music" in text:

        return play_pause()

    if "play music" in text:

        return play_pause()

    if "next song" in text:

        return next_track()

    if "previous song" in text:

        return previous_track()

    if "volume up" in text:

        return volume_up()

    if "volume down" in text:

        return volume_down()

    if "mute" in text:

        return mute()

    # =================================
    # DESKTOP CONTROL
    # =================================

    if "click" == text:

        return click()

    if "double click" in text:

        return double_click()

    if "right click" in text:

        return right_click()

    if "scroll down" in text:

        return scroll_down()

    if "scroll up" in text:

        return scroll_up()

    if "select all" in text:

        return select_all()

    if "copy" in text:

        return copy()

    if "paste" in text:

        return paste()

    if "press enter" in text:

        return press_enter()

    # =================================
    # YOUTUBE
    # =================================

    if "open youtube" in text:

        return open_youtube()

    if "open google" in text:

        return open_google()

    # =================================
    # SONG PLAYING
    # =================================

    if "play song" in text:

        return browser.play_first_video("latest songs")

    if "play devotional song" in text:

        return browser.play_first_video(
            "devotional songs"
        )

    if "kalabhairava ashtakam" in text:

        return browser.play_first_video(
            "Kalabhairava Ashtakam"
    )

    if "hanuman chalisa" in text:

        return browser.play_first_video(
            "Hanuman Chalisa"
        )
    # =================================
    # DESKTOP AGENT
    # =================================
    if "open downloads" in text:
        return open_downloads()

    if "open documents" in text:
        return open_documents()

    if "open desktop" in text:
        return open_desktop()

    if "take screenshot" in text:
        return screenshot()

    if "save file" in text:
        return save()

    if "undo" == text:
        return undo()
    
    if "close notepad" in text:
        return close_notepad()
    # =================================
    # SEARCH
    # =================================

    if text.startswith(
        "search google"
    ):

        query = text.replace(
            "search google",
            ""
        ).strip()

        return search_google(
            query
        )

    if text.startswith(
        "search youtube"
    ):

        query = text.replace(
            "search youtube",
            ""
        ).strip()

        return search_youtube(
            query
        )

    if "next tab" in text:

        pyautogui.hotkey(
            "ctrl",
            "tab"
        )

        return "Next tab"


    if "close tab" in text:

        pyautogui.hotkey(
            "ctrl",
            "w"
        )

        return "Closing tab"


    if "refresh page" in text:

        pyautogui.press(
            "f5"
        )

        return "Refreshing page"
    # =================================
    # NO MATCH
    # =================================

    return None