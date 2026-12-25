from pathlib import Path

import pandas as pd
import json

ROOT = Path(__file__).resolve().parents[1]

FEATURE_COLUMNS = [
    "SD_front",
    "SD_left",
    "SD_right",
    "SD_back"
]

TARGET_COLUMN = "action"


def load_dataset():
    return pd.read_csv(
        ROOT / "data/raw/sensor_readings_4.data",
        header=None,
        names=FEATURE_COLUMNS + [TARGET_COLUMN]
    )


def load_splits():
    with open(ROOT / "data/splits.json") as file:
        config = json.load(file)

    df = load_dataset()

    datasets = {}

    for name in ["train", "validation", "test"]:
        start = config[name]["start"]
        end = config[name]["end"]

        datasets[name] = df.iloc[start:end].copy()

    return datasets