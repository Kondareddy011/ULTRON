
# router/command_normalizer.py

ALIASES = {

    # WAKE WORD ERRORS

    "service": "jarvis",
    "nerves": "jarvis",
    "jarvice": "jarvis",
    "jervis": "jarvis",

    # SONGS

    "play the first song": "play song",
    "play first song": "play song",
    "play the song": "play song",

    "stop the song": "pause song",
    "pause the song": "pause song",

    "resume the song": "play music",
    "continue playing": "play music",

    # APPS

    "does notepad": "close notepad",
    "close notebook": "close notepad",

    "open you tube": "open youtube",
    "open folders": "open file manager",
    "whatsapp": "open whatsapp",

    "facebook": "open facebook",

    "file manager": "open file manager",

    "downloads": "open downloads",
    


    # VOLUME

    "increase volume": "volume up",
    "decrease volume": "volume down",

    "volume increase": "volume up",
    "volume decrease": "volume down",

    "volume high": "volume up",
    "volume low": "volume down",

    # EXIT

    "exitit": "exit",
    "ex it": "exit",
    "exit it": "exit",

    "good bye": "goodbye",
    "ex": "exit",

    # SLEEP

    "sleep mode": "sleep",
    "go sleep": "sleep",

    # BROWSER

    "close the current youtube section": "close tab",
    "close youtube tab": "close tab",
    "close current tab": "close tab",
}


def normalize(command): 
    command = command.lower().strip() 
    # exact match aliases only 
    if command in ALIASES: 
        return ALIASES[command] 
    return command