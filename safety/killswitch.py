import time
from pynput import keyboard
import config

kill = False
start_time = time.time()

def in_grace():
    return time.time() - start_time < config.LOGIN_GRACE_SECONDS

def start():
    def on_press(key):
        global kill
        try:
            if key.char == config.KILL_SWITCH_KEY:
                kill = True
                return False
        except:
            pass

    keyboard.Listener(on_press=on_press).start()
