import pyttsx3
import threading
import queue
import time

class TextToSpeechManager:
    def __init__(self):
        self.speech_queue = queue.Queue()
        self.last_spoken_time = 0
        self.cooldown_seconds = 2.5  # Prevents repeating the same warning too fast
        
        # Start background worker thread
        self.thread = threading.Thread(target=self._speech_worker, daemon=True)
        self.thread.start()

    def _speech_worker(self):
        engine = pyttsx3.init()
        engine.setProperty('rate', 160)  # Speech speed
        engine.setProperty('volume', 0.9)
        
        while True:
            text = self.speech_queue.get()
            if text is None:
                break
            engine.say(text)
            engine.runAndWait()
            self.speech_queue.task_done()

    def speak(self, text):
        current_time = time.time()
        # Ensure we don't flood the voice queue with repetitive alerts
        if current_time - self.last_spoken_time > self.cooldown_seconds:
            self.speech_queue.put(text)
            self.last_spoken_time = current_time