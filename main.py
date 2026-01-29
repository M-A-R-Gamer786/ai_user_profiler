# main.py
import time
import sys
import os
from pandas import concat

# Config & Safety
import config
from safety import killswitch
from ui.verifier import verify
from ml.features import extract_features
from ml.model import BehaviorModel
from ml.explain import explain
from ml.fatigue import fatigue_indicators
from ml.model_version import save_model_version, rollback
from monitoring.mouse_monitor import MouseMonitor
from monitoring.keyboard_monitor import KeyboardMonitor

# --------------------------
# Setup
# --------------------------
events = []

killswitch.start()

MouseMonitor(events).start()
KeyboardMonitor(events).start()

# Ensure user folder exists
os.makedirs(config.USER_FOLDER, exist_ok=True)

# Load user profile
try:
    model = BehaviorModel.load(config.MODEL_FILE)
except FileNotFoundError:
    print(f"No model found for user {config.CURRENT_USER}. Please run train.py first.")
    sys.exit(1)

# Baseline for explainability and fatigue
baseline_features = None
if os.path.exists(config.MODEL_FILE):
    baseline_features = extract_features([])  # Empty frame just for schema

strikes = 0

# --------------------------
# Main Loop
# --------------------------
while True:
    time.sleep(config.WINDOW_SECONDS)

    if killswitch.kill:
        print("Kill switch triggered. Exiting.")
        sys.exit(0)

    if killswitch.in_grace():
        events.clear()
        continue

    features = extract_features(events)
    events.clear()

    if features is None:
        continue

    # Score behavior
    score = model.score(features)

    # Fatigue indicators
    fatigue = fatigue_indicators(features, baseline_features)
    for k, v in fatigue.items():
        if v:
            print(f"[Fatigue indicator] {k} detected.")

    # Explainable AI: why unusual
    explanations = explain(features, baseline_features) if score < config.MODEL_THRESHOLD else []

    # Strike system
    if score < config.MODEL_THRESHOLD:
        strikes += 1
    else:
        strikes = max(0, strikes - 1)

    # Trigger verification if strikes exceeded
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

            # Optional incremental learning
            model.update(features)
            save_model_version(model)  # Save new version automatically

    # Optional debug info
    print(f"[Debug] Score: {score:.3f}, Strikes: {strikes}")
