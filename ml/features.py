import pandas as pd
import numpy as np

def extract_features(events):
    df = pd.DataFrame(events)
    if df.empty:
        return None

    features = {}

    moves = df[df["type"] == "move"]
    if len(moves) > 1:
        dx = moves["x"].diff()
        dy = moves["y"].diff()
        dt = moves["t"].diff()
        speed = (dx**2 + dy**2)**0.5 / dt
        features["avg_speed"] = speed.mean()
        features["max_speed"] = speed.max()
    else:
        features["avg_speed"] = 0
        features["max_speed"] = 0

    clicks = df[df["type"] == "click"]
    features["click_rate"] = len(clicks)

    keys = df[df["type"].str.contains("key")]
    features["keystroke_rate"] = len(keys)

    return pd.DataFrame([features]).fillna(0)
