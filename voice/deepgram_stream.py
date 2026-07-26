# voice/deepgram_stream.py

import asyncio
import pyaudio

from deepgram import (
    DeepgramClient,
    LiveTranscriptionEvents,
    LiveOptions
)

from config import (
    DEEPGRAM_API_KEY
)


class DeepgramStream:

    def __init__(self):

        self.dg = DeepgramClient(
            DEEPGRAM_API_KEY
        )

        self.connection = None

        self.latest_text = ""

    async def connect(self):

        self.connection = (
            self.dg.listen.websocket.v("1")
        )

        async def on_message(
            self_,
            result,
            **kwargs
        ):

            sentence = (
                result.channel
                .alternatives[0]
                .transcript
            )

            if sentence:

                self.latest_text = sentence

                print(
                    f"\rYou: {sentence}",
                    end=""
                )

        self.connection.on(
            LiveTranscriptionEvents.Transcript,
            on_message
        )

        options = LiveOptions(
            model="nova-2",
            language="en-IN",
            smart_format=True,
            interim_results=True
        )

        await self.connection.start(
            options
        )

    async def start_microphone(self):

        audio = pyaudio.PyAudio()

        stream = audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1024
        )

        while True:

            data = stream.read(
                1024,
                exception_on_overflow=False
            )

            await self.connection.send(
                data
            )