"""Exploratory data analysis for the NAVIS AI dataset."""

import json

import matplotlib.pyplot as plt
import numpy as np

from src.data import ROOT, FEATURE_COLUMNS, load_dataset


# Configuration
EXPECTED_CLASSES = {
    "Move-Forward",
    "Slight-Right-Turn",
    "Sharp-Right-Turn",
    "Slight-Left-Turn",
}

TRAIN_RATIO = 0.60
VALIDATION_END_RATIO = 0.80
GAP = 18
SAMPLING_RATE = 9

REPORT_DIR = ROOT / "reports" / "eda"


def explore_dataset(df):
    """Display basic dataset information and statistics."""

    print("\n--- DATASET PREVIEW ---")
    print(df.head().to_string())

    print("\n--- DATASET SHAPE ---")
    print(df.shape)

    print("\n--- DATASET INFO ---")
    df.info()

    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df.describe().to_string())

    print("\n--- MISSING VALUES ---")
    print(df.isna().sum())

    print("\n--- DUPLICATE ROWS ---")
    print(df.duplicated().sum())

    print("\n--- ACTION DISTRIBUTION ---")
    print(df["action"].value_counts())


def validate_dataset(df):
    """Check dataset shape, sensor values and action labels."""

    print("\n--- DATA VALIDATION ---")

    values = df[FEATURE_COLUMNS].to_numpy()

    print("Correct shape:", df.shape == (5456, 5))
    print("All values finite:", np.isfinite(values).all())
    print("Negative distances:", (values < 0).sum())

    print(
        "Correct action classes:",
        set(df["action"].unique()) == EXPECTED_CLASSES
    )


def create_chronological_split(df):
    """Split sequential observations without shuffling."""

    n_samples = len(df)

    train_end = int(n_samples * TRAIN_RATIO)
    val_end = int(n_samples * VALIDATION_END_RATIO)

    datasets = {
        "Train": df.iloc[:train_end].copy(),
        "Validation": df.iloc[
            train_end + GAP:val_end
        ].copy(),
        "Test": df.iloc[
            val_end + GAP:
        ].copy(),
    }

    print("\n--- CHRONOLOGICAL SPLIT ---")

    for name, dataset in datasets.items():
        print(f"{name}: {dataset.shape}")

    print("Excluded samples:", 2 * GAP)

    split_config = {
        "total_samples": n_samples,
        "strategy": "chronological",
        "gap": GAP,
        "train": {
            "start": 0,
            "end": train_end
        },
        "validation": {
            "start": train_end + GAP,
            "end": val_end
        },
        "test": {
            "start": val_end + GAP,
            "end": n_samples
        }
    }

    return datasets, split_config


def check_class_coverage(datasets):
    """Check whether each split contains all action classes."""

    print("\n--- CLASS COVERAGE ---")

    for name, dataset in datasets.items():

        actual_classes = set(dataset["action"].unique())
        missing_classes = EXPECTED_CLASSES - actual_classes

        print(f"\n{name}:")
        print("All classes present:", not missing_classes)
        print("Missing classes:", missing_classes)


def save_split_config(config):
    """Save split boundaries for reproducible experiments."""

    path = ROOT / "data" / "splits.json"

    with open(path, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=4)

    print("\nSplit configuration saved.")


def save_plot(filename):
    """Save, display and close the current figure."""

    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / filename,
        dpi=150
    )

    plt.show()
    plt.close()


def plot_sensor_histograms(train_df):
    """Visualize numerical sensor distributions."""

    train_df[FEATURE_COLUMNS].hist(
        bins=30,
        figsize=(12, 8),
        color="teal",
        edgecolor="black"
    )

    plt.suptitle("Robot Sensor Distributions")

    save_plot("sensor_histograms.png")


def plot_sensor_boxplots(train_df):
    """Visualize sensor quartiles and potential outliers."""

    plt.figure(figsize=(10, 6))

    plt.boxplot(
        [train_df[col] for col in FEATURE_COLUMNS],
        tick_labels=FEATURE_COLUMNS,
        patch_artist=True,
        boxprops={
            "facecolor": "teal",
            "alpha": 0.5
        }
    )

    plt.title("Robot Sensor Boxplots")
    plt.ylabel("Distance")
    plt.grid(axis="y", alpha=0.3)

    save_plot("sensor_boxplots.png")


def plot_correlation_matrix(train_df):
    """Calculate and visualize sensor correlations."""

    correlation = train_df[FEATURE_COLUMNS].corr()

    print("\n--- CORRELATION MATRIX ---")
    print(correlation.round(3))

    plt.figure(figsize=(8, 6))

    plt.imshow(
        correlation,
        cmap="coolwarm",
        vmin=-1,
        vmax=1
    )

    plt.colorbar(label="Correlation")

    positions = range(len(FEATURE_COLUMNS))

    plt.xticks(
        positions,
        FEATURE_COLUMNS,
        rotation=45
    )

    plt.yticks(
        positions,
        FEATURE_COLUMNS
    )

    for i in positions:
        for j in positions:

            plt.text(
                j,
                i,
                f"{correlation.iloc[i, j]:.2f}",
                ha="center",
                va="center"
            )

    plt.title("Sensor Correlation Matrix")

    save_plot("correlation_matrix.png")


def plot_sensor_time_series(train_df):
    """Visualize the first 500 sequential sensor measurements."""

    sample = train_df.head(500)

    time_seconds = sample.index / SAMPLING_RATE

    plt.figure(figsize=(12, 6))

    plt.plot(
        time_seconds,
        sample["SD_front"],
        label="Front Sensor"
    )

    plt.plot(
        time_seconds,
        sample["SD_left"],
        label="Left Sensor"
    )

    plt.title("Sensor Measurements Over Time")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Distance")
    plt.legend()
    plt.grid(alpha=0.3)

    save_plot("sensor_time_series.png")


def plot_action_distribution(train_df):
    """Visualize class imbalance in the training dataset."""

    action_counts = train_df["action"].value_counts()

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        action_counts.index,
        action_counts.values,
        color="teal"
    )

    plt.bar_label(bars)

    plt.title("Training Action Distribution")
    plt.xlabel("Robot Action")
    plt.ylabel("Number of Samples")
    plt.xticks(rotation=15)

    save_plot("action_distribution.png")


def main():
    """Execute the complete exploratory data analysis."""

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_dataset()

    explore_dataset(df)
    validate_dataset(df)

    datasets, split_config = create_chronological_split(df)

    check_class_coverage(datasets)
    save_split_config(split_config)

    train_df = datasets["Train"]

    plot_sensor_histograms(train_df)
    plot_sensor_boxplots(train_df)
    plot_correlation_matrix(train_df)
    plot_sensor_time_series(train_df)
    plot_action_distribution(train_df)

    print("\nEDA completed successfully.")


if __name__ == "__main__":
    main()