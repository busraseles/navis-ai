import numpy as np

from src.data import (
    load_dataset,
    load_splits,
    FEATURE_COLUMNS
)


def test_dataset_shape():
    df = load_dataset()
    assert df.shape == (5456, 5)


def test_missing_values():
    df = load_dataset()
    assert df.isna().sum().sum() == 0


def test_sensor_values():
    df = load_dataset()

    values = df[FEATURE_COLUMNS].to_numpy()

    assert np.isfinite(values).all()
    assert (values >= 0).all()


def test_action_classes():
    df = load_dataset()

    assert set(df["action"].unique()) == {
        "Move-Forward",
        "Sharp-Right-Turn",
        "Slight-Right-Turn",
        "Slight-Left-Turn"
    }


def test_chronological_split():
    datasets = load_splits()

    train = datasets["train"]
    val = datasets["validation"]
    test = datasets["test"]

    assert train.index.max() < val.index.min()
    assert val.index.max() < test.index.min()


def test_split_gap():
    datasets = load_splits()

    train = datasets["train"]
    val = datasets["validation"]
    test = datasets["test"]

    assert val.index.min() - train.index.max() - 1 == 18
    assert test.index.min() - val.index.max() - 1 == 18