import time
from pynput import mouse

class MouseMonitor:
    def __init__(self, buffer):
        self.buffer = buffer

    def on_move(self, x, y):
        self.buffer.append({
            "t": time.time(),
            "type": "move",
            "x": x,
            "y": y
        })

    def on_click(self, x, y, button, pressed):
        if pressed:
            self.buffer.append({
                "t": time.time(),
                "type": "click",
                "button": button.name
            })

    def start(self):
        mouse.Listener(
            on_move=self.on_move,
            on_click=self.on_click
        ).start()
