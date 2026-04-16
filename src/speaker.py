import pyttsx3
import time

class Speaker:
    def __init__(self, cooldown=2.0):
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 160)
        self.last_text = None
        self.last_time = 0
        self.cooldown = cooldown

    def speak(self, text):
        now = time.time()

        # Avoid repeating same sentence too frequently
        if text == self.last_text and (now - self.last_time) < self.cooldown:
            return

        self.engine.say(text)
        self.engine.runAndWait()

        self.last_text = text
        self.last_time = now
