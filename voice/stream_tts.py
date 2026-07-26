# voice/stream_tts.py

import queue
import threading

from voice.tts import speak


class StreamTTS:

    def __init__(self):

        self.tts_queue = queue.Queue()

        self.worker = threading.Thread(
            target=self.process_queue,
            daemon=True
        )

        self.worker.start()

    def process_queue(self):

        while True:

            text = self.tts_queue.get()

            if text:

                try:

                    speak(text)

                except Exception as e:

                    print(
                        f"TTS Error: {e}"
                    )

    def add(self, text):

        self.tts_queue.put(text)


stream_tts = StreamTTS()