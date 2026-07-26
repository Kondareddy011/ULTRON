import asyncio
import tempfile
import os

import edge_tts
import pygame

VOICE = "en-US-GuyNeural"

pygame.mixer.init()


async def generate(text, filename):

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE
    )

    await communicate.save(filename)


import threading

def _play(text):

    if not text.strip():
        return

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    )

    temp_file.close()

    try:

        asyncio.run(
            generate(
                text,
                temp_file.name
            )
        )

        pygame.mixer.music.load(
            temp_file.name
        )

        pygame.mixer.music.play()

    except Exception as e:

        print(
            f"TTS Error: {e}"
        )


def speak(text):

    threading.Thread(
        target=_play,
        args=(text,),
        daemon=True
    ).start()