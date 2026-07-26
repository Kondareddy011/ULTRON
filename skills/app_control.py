# skills/app_control.py

import os
import subprocess


def open_notepad():

    subprocess.Popen(
        "notepad.exe"
    )

    return "Opening Notepad"

def close_notepad():

    os.system(
        "taskkill /f /im notepad.exe"
    )

    return "Closing Notepad"

def open_calculator():

    subprocess.Popen(
        "calc.exe"
    )

    return "Opening Calculator"


def open_cmd():

    subprocess.Popen(
        "cmd.exe"
    )

    return "Opening Command Prompt"


def open_vscode():

    os.system(
        "code"
    )

    return "Opening VS Code"


def open_chrome():

    os.system(
        "start chrome"
    )

    return "Opening Chrome"

def close_chrome():

    os.system(
        "taskkill /f /im chrome.exe"
    )

    return "Closing Chrome"

def shutdown_pc():

    os.system(
        "shutdown /s /t 5"
    )

    return "Shutting down computer"


def restart_pc():

    os.system(
        "shutdown /r /t 5"
    )

    return "Restarting computer"

def open_file_manager():

    subprocess.Popen(
        "explorer.exe"
    )

    return "Opening File Manager"


def open_downloads():

    os.startfile(
        os.path.join(
            os.path.expanduser("~"),
            "Downloads"
        )
    )

    return "Opening Downloads"
def open_whatsapp():

    os.system(
        "start whatsapp:"
    )

    return "Opening WhatsApp"
def close_whatsapp():

    os.system(
        "taskkill /f /im WhatsApp.exe"
    )

    return "Closing WhatsApp"