# tray_app.py
import threading
import time
import sys
import os
from PIL import Image, ImageDraw
import pystray
from tkinter import Tk, Label
from monitoring.mouse_monitor import MouseMonitor
from monitoring.keyboard_monitor import KeyboardMonitor
from ml.features import extract_features
from ml.model import BehaviorModel
from ml.model_version import rollback, save_model_version
from ml.explain import explain
from ml.fatigue import fatigue_indicators
import config
from ui.verifier import verify
from safety import killswitch

# --------------------------
# Global state
# --------------------------
events = []
monitoring = True
strikes = 0
baseline_features = None

# --------------------------
# Setup monitors
# --------------------------
MouseMonitor(events).start()
KeyboardMonitor(events).start()
killswitch.start()

try:
    model = BehaviorModel.load(config.MODEL_FILE)
except FileNotFoundError:
    print(f"No model for {config.CURRENT_USER}. Run train.py first.")
    sys.exit(1)

baseline_features = extract_features([])

# --------------------------
# Helper functions
# --------------------------

def pause_resume(icon, item):
    global monitoring
    monitoring = not monitoring
    icon.update_menu()
    print("Monitoring paused" if not monitoring else "Monitoring resumed")

def rollback_model(icon, item):
    rollback()
    print("Model rolled back to last version")

def retrain_model(icon, item):
    print("Starting retraining...")
    os.system("python train.py")  # launches training GUI
    # reload model after training
    global model
    model = BehaviorModel.load(config.MODEL_FILE)
    print("Retraining completed")

def show_stats(icon, item):
    root = Tk()
    root.title("Behavior Session Stats")
    root.geometry("300x100")
    label = Label(root, text=f"Current strikes: {strikes}")
    label.pack(pady=10)
    root.after(5000, root.destroy)  # auto-close after 5s
    root.mainloop()

def exit_app(icon, item):
    print("Exiting tray app...")
    icon.stop()
    sys.exit(0)

# --------------------------
# Main monitoring loop
# --------------------------
def monitor_loop():
    global strikes, monitoring
    while True:
        time.sleep(config.WINDOW_SECONDS)
        if killswitch.kill:
            print("Kill switch triggered. Exiting monitoring loop.")
            sys.exit(0)
        if not monitoring:
            events.clear()
            continue

        features = extract_features(events)
        events.clear()
        if features is None:
            continue

        score = model.score(features)

        # Fatigue advisory
        fatigue = fatigue_indicators(features, baseline_features)
        for k, v in fatigue.items():
            if v:
                print(f"[Fatigue] {k} detected")

        # Explainable AI
        explanations = explain(features, baseline_features) if score < config.MODEL_THRESHOLD else []

        # Strike system
        if score < config.MODEL_THRESHOLD:
            strikes += 1
        else:
            strikes = max(0, strikes - 1)

        if strikes >= config.STRIKES_REQUIRED:
            print("=== Verification triggered ===")
            if explanations:
                print("Reason(s) flagged:")
                for r in explanations:
                    print(" -", r)

            if not verify():
                print("Verification failed. Exiting safely.")
                sys.exit(0)
            else:
                print("Verification successful. Resetting strikes.")
                strikes = 0
                model.update(features)
                save_model_version(model)

# --------------------------
# Helper: create tray icon
# --------------------------
def create_image():
    # Simple black square icon
    img = Image.new('RGB', (64, 64), color="black")
    d = ImageDraw.Draw(img)
    d.text((10, 25), "BA", fill="white")
    return img

def run_tray():
    menu = pystray.Menu(
        pystray.MenuItem(
            lambda item: "Pause Monitoring" if monitoring else "Resume Monitoring",
            pause_resume
        ),
        pystray.MenuItem("Rollback Model", rollback_model),
        pystray.MenuItem("Retrain Model", retrain_model),
        pystray.MenuItem("Show Stats", show_stats),
        pystray.MenuItem("Exit", exit_app)
    )
    icon = pystray.Icon("BehaviorAuth", create_image(), "BehaviorAuth", menu)
    icon.run()

# --------------------------
# Run monitor loop in background
# --------------------------
threading.Thread(target=monitor_loop, daemon=True).start()
run_tray()
