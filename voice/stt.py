# voice/stt.py

import speech_recognition as sr

recognizer = sr.Recognizer()

recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.6

_calibrated = False


def listen():

    global _calibrated

    try:

        with sr.Microphone() as source:

            if not _calibrated:

                print("Calibrating microphone...")

                recognizer.adjust_for_ambient_noise(
                    source,
                    duration=1
                )

                _calibrated = True

            print("\nListening...")

            audio = recognizer.listen(
                source,
                timeout=2,
                phrase_time_limit=3
            )

        text = recognizer.recognize_google(
            audio,
            language="en-IN"
        )

        text = text.strip()

        if text:

            print(f"You: {text}")

        return text

    except sr.WaitTimeoutError:
        return None

    except sr.UnknownValueError:
        return None

    except Exception as e:

        print(f"STT Error: {e}")

        return None