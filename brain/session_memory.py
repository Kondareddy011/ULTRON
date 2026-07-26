# brain/session_memory.py

class SessionMemory:

    def __init__(self):

        self.current_app = None

        self.current_url = None

        self.last_command = None

        self.last_response = None

        self.current_song = None

        self.current_video = None


memory = SessionMemory()