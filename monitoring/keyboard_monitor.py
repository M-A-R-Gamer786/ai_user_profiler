import time
from pynput import keyboard

class KeyboardMonitor:
    def __init__(self, buffer):
        self.buffer = buffer

    def on_press(self, key):
        self.buffer.append({
            "t": time.time(),
            "type": "key_down"
        })

    def on_release(self, key):
        self.buffer.append({
            "t": time.time(),
            "type": "key_up"
        })

    def start(self):
        keyboard.Listener(
            on_press=self.on_press,
            on_release=self.on_release
        ).start()
