
# main.py

import time
import re

from voice.stt import listen
from voice.tts import speak

from voice.wakeword import (
    contains_wake_word,
    remove_wake_word
)

from router.action_router import router

from router.vision_router import (
    requires_vision
)

from router.command_normalizer import (
    normalize
)

from brain.memory import (
    init_db,
    save_memory
)

from brain.gemini_stream_agent import (
    stream_response
)

from brain.vision_agent import (
    analyze_screen
)

from skills.screen_control import (
    capture_screen,
    click_position
)

# ==================================
# SETTINGS
# ==================================

ACTIVE_MODE = False

SLEEP_WORDS = [

    "sleep",

    "go to sleep",

    "stop listening",

    "offline mode",

    "go offline"
]

EXIT_WORDS = [

    "exit",
    "quit",
    "goodbye",

    "close jarvis",
    "stop jarvis",
    "shutdown jarvis",
    "terminate",
    "ex",
    "shut down",
    "shutdown"
]


# ==================================
# VISION HANDLER
# ==================================

def handle_vision(command):

    try:

        speak(
            "Analyzing screen"
        )

        image_path = capture_screen()

        result = analyze_screen(
            image_path,
            command
        )

        print(
            f"\nVISION:\n{result}"
        )

        match = re.search(
            r"\((\d+),\s*(\d+)\)",
            result
        )

        if match:

            x = int(
                match.group(1)
            )

            y = int(
                match.group(2)
            )

            click_position(
                x,
                y
            )

            speak(
                "Clicked."
            )

        return result

    except Exception as e:

        print(
            f"Vision Error: {e}"
        )

        return None

# ==================================
# MAIN
# ==================================

def main():

    global ACTIVE_MODE
    global LAST_WAKE_TIME

    init_db()

    print("=" * 60)
    print("JARVIS V2 ONLINE")
    print("=" * 60)

    speak(
        "Jarvis online"
    )

    while True:

        try:

            start = time.time()

            user_text = listen()

            if not user_text:

                continue

            print(
                f"\n[STT] "
                f"{time.time()-start:.2f}s"
            )

            text = user_text.lower()

            # ==========================
            # WAKE WORD
            # ==========================

            if contains_wake_word(text):

                if not ACTIVE_MODE:

                    ACTIVE_MODE = True

                    speak(
                        "yes boss."
                    )

                    print(
                        "[ACTIVE MODE ENABLED]"
                    )

                command = remove_wake_word(text)
                

            else:

                if not ACTIVE_MODE:

                    continue

                command = text

            command = normalize(
                command
            )

            command = (
                command.strip()
            )

            print(
                f"\nCOMMAND: {command}"
            )

            # ==========================
            # EMPTY COMMAND
            # ==========================

            if command == "":

                print("[WAKEWORD ONLY]")

                speak("Yes boss?")

                continue

            # ==========================
            # VOLUME SHORTCUT
            # ==========================

            if command == "volume":

                speak(
                    "Say volume up or volume down"
                )

                continue

            if command in SLEEP_WORDS:

                ACTIVE_MODE = False

                speak(
                    "Going to sleep."
                )

                print(
                    "[ACTIVE MODE DISABLED]"
                )

                continue

            # ==========================
            # EXIT
            # ==========================
            command = normalize(command)
            if command in EXIT_WORDS:

                speak(
                    "Goodbye boss"
                )

                print(
                    "\nJARVIS shutting down..."
                )

                time.sleep(2)

                try:
                    import pygame
                    pygame.mixer.stop()
                except:
                    pass

                return   

            # ==========================
            # MULTI COMMANDS
            # ==========================

            if " and " in command:

                commands = (
                    command.split(
                        " and "
                    )
                )

            else:

                commands = [
                    command
                ]

            handled = False

            for cmd in commands:

                cmd = cmd.strip()

                # ======================
                # VISION
                # ======================

                if requires_vision(
                    cmd
                ):

                    handle_vision(
                        cmd
                    )

                    handled = True

                    continue

                # ======================
                # ROUTER
                # ======================

                action = (
                    router.execute(
                        cmd
                    )
                )

                print(
                    f"[ACTION RESULT] "
                    f"{action}"
                )

                if action:

                    print(
                        f"\nACTION: "
                        f"{action}"
                    )

                    speak(
                        action
                    )

                    handled = True

            # ==========================
            # AI FALLBACK
            # ==========================

            if not handled:

                print(
                    "\n[JARVIS THINKING]"
                )

                answer = (
                    stream_response(
                        command
                    )
                )

                save_memory(
                    command,
                    answer
                )

            LAST_WAKE_TIME = (
                time.time()
            )

        except KeyboardInterrupt:

            print(
                "\nManual Shutdown"
            )

            break

        except Exception as e:

            print(
                f"\nERROR: {e}"
            )

if __name__ == "__main__":

    main()
