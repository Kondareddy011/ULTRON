# voice/stream_tts.py

import queue
import threading

from voice.tts import speak


class StreamTTS:

    def __init__(self):

        self.queue = queue.Queue()

        self.worker = threading.Thread(
            target=self.run,
            daemon=True
        )

        self.worker.start()

    def run(self):

        while True:

            text = self.queue.get()

            if text:

                speak(text)

    def add(self, text):

        self.queue.put(text)


stream_tts = StreamTTS()