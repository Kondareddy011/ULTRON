# router/action_router.py

from skills.app_control import *
from skills.browser_control import *
from skills.desktop_agent import *
from skills.media_control import *
from skills.system_control import *


class ActionRouter:

    def __init__(self):

        self.routes = {

            # APPS

            "open chrome": open_chrome,
            "close chrome": close_chrome,

            "open notepad": open_notepad,
            "close notepad": close_notepad,

            "open calculator": open_calculator,
            "open cmd": open_cmd,
            "open vscode": open_vscode,

            # BROWSER

            "open youtube": open_youtube,
            "open google": open_google,

            # SONGS

            "play song":
                lambda: play_song(
                    "latest telugu songs"
                ),

            "play a song":
                lambda: play_song(
                    "latest telugu songs"
                ),

            "play devotional song":
                lambda: play_song(
                    "telugu devotional songs"
                ),

            "kalabhairava ashtakam":
                lambda: play_song(
                    "Kalabhairava Ashtakam"
                ),

            "hanuman chalisa":
                lambda: play_song(
                    "Hanuman Chalisa"
                ),

            # MEDIA

            "pause music": play_pause,
            "play music": play_pause,

            "next song": next_track,
            "previous song": previous_track,

            "volume up": volume_up,
            "volume down": volume_down,

            "increase volume": volume_up,
            "decrease volume": volume_down,

            "raise volume": volume_up,
            "lower volume": volume_down,

            "mute": mute,

            # DESKTOP

            "copy": copy,
            "paste": paste,
            "select all": select_all,
            "save": save,
            "screenshot": screenshot,

            # SYSTEM

            "cpu usage": cpu_usage,
            "ram usage": ram_usage,
            "battery": battery_status,

            "stop song": play_pause,
            "stop the song": play_pause,
            "pause song": play_pause,
            "pause the song": play_pause,
            "resume song": play_pause,

            # FILES

            "open file manager": open_file_manager,
            "open folders": open_file_manager,

            "open downloads": open_downloads,

            # SOCIAL

            "open whatsapp": open_whatsapp,

            "facebook": open_facebook,
            "open facebook": open_facebook,

            # BROWSER

            "close tab": close_tab,

            # SYSTEM

            "shutdown": shutdown_pc,
            "restart": restart_pc,
            "close whatsapp": close_whatsapp,
            "close download": "close tab",
            "close downloads": "close tab",
        }

    def execute(self, text):

        text = text.lower().strip()

        for command, action in self.routes.items():

            if command in text:

                print(
                    f"[ROUTER MATCH] {command}"
                )

                return action()

        return None


router = ActionRouter()