"""
Collects multiple sessions of owner behavior
and trains a stable baseline model.
"""

import time
import pickle
import config
from monitoring.mouse_monitor import MouseMonitor
from monitoring.keyboard_monitor import KeyboardMonitor
from ml.features import extract_features
from ml.model import BehaviorModel

SESSIONS = 10
WINDOW = config.WINDOW_SECONDS

all_features = []
events = []

MouseMonitor(events).start()
KeyboardMonitor(events).start()

print("Training started. Use the computer normally.")

for i in range(SESSIONS):
    time.sleep(WINDOW)
    features = extract_features(events)
    events.clear()

    if features is not None:
        all_features.append(features)

print("Training model...")
model = BehaviorModel()
model.train(
    all_features[0].append(all_features[1:], ignore_index=True)
)

model.save(config.MODEL_FILE)
print("Training complete.")
