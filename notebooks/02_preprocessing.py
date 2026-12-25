"""Controlled preprocessing experiments for robot sensor data."""

import numpy as np
import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    StandardScaler,
    MinMaxScaler,
    RobustScaler,
)

from src.data import FEATURE_COLUMNS, load_splits


# Experiment configuration
SAMPLE_SIZE = 20
OUTLIER_VALUE = 50.0
TEST_SENSOR_VALUE = 1.5


def create_dirty_sample(train_df):
    """Create controlled missing values and an artificial outlier."""

    clean_df = train_df.head(SAMPLE_SIZE).copy()
    dirty_df = clean_df.copy()

    dirty_df.loc[0, "SD_front"] = np.nan
    dirty_df.loc[1, "SD_left"] = np.nan
    dirty_df.loc[2, "SD_front"] = OUTLIER_VALUE

    print("\n--- DIRTY SAMPLE ---")
    print(dirty_df.to_string())

    print("\n--- MISSING VALUES ---")
    print(dirty_df.isna().sum())

    return clean_df, dirty_df


def compare_mean_median(clean_df, dirty_df):
    """Compare the effect of corrupted data on mean and median."""

    comparison = pd.DataFrame({
        "Clean": [
            clean_df["SD_front"].mean(),
            clean_df["SD_front"].median()
        ],
        "Dirty": [
            dirty_df["SD_front"].mean(),
            dirty_df["SD_front"].median()
        ]
    }, index=["Mean", "Median"])

    print("\n--- MEAN VS MEDIAN ---")
    print(comparison.round(4))


def compare_imputation(dirty_df):
    """Compare mean and median imputation strategies."""

    features = dirty_df[FEATURE_COLUMNS]

    mean_imputer = SimpleImputer(strategy="mean")
    median_imputer = SimpleImputer(strategy="median")

    mean_imputer.fit_transform(features)

    median_result = median_imputer.fit_transform(features)

    comparison = pd.DataFrame({
        "Sensor": FEATURE_COLUMNS,
        "Mean": mean_imputer.statistics_,
        "Median": median_imputer.statistics_
    })

    print("\n--- IMPUTATION COMPARISON ---")
    print(comparison.round(4))

    print("\n--- MEDIAN IMPUTATION ---")

    result_df = pd.DataFrame(
        median_result,
        columns=FEATURE_COLUMNS
    )

    print(result_df.head())


def compare_scalers(clean_df):
    """Evaluate scaler sensitivity to an artificial outlier."""

    clean_sensor = clean_df[["SD_front"]].copy()
    outlier_sensor = clean_sensor.copy()

    outlier_sensor.iloc[2, 0] = OUTLIER_VALUE

    sample = pd.DataFrame({
        "SD_front": [TEST_SENSOR_VALUE]
    })

    scalers = {
        "StandardScaler": StandardScaler,
        "MinMaxScaler": MinMaxScaler,
        "RobustScaler": RobustScaler
    }

    results = []

    for name, scaler_class in scalers.items():

        clean_scaler = scaler_class()
        dirty_scaler = scaler_class()

        clean_scaler.fit(clean_sensor)
        dirty_scaler.fit(outlier_sensor)

        clean_value = clean_scaler.transform(sample)[0, 0]
        dirty_value = dirty_scaler.transform(sample)[0, 0]

        results.append({
            "Scaler": name,
            "Clean": clean_value,
            "With Outlier": dirty_value,
            "Difference": abs(clean_value - dirty_value)
        })

    print("\n--- SCALER COMPARISON ---")
    print(pd.DataFrame(results).round(4))


def run_preprocessing_pipeline(train_df, val_df):
    """Fit preprocessing on training data and transform validation data."""

    X_train = train_df[FEATURE_COLUMNS].copy()
    X_val = val_df[FEATURE_COLUMNS].copy()

    # Simulate missing sensor measurements.
    X_train.iloc[0, 0] = np.nan
    X_train.iloc[1, 1] = np.nan
    X_val.iloc[0, 0] = np.nan

    preprocessor = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    X_train_ready = preprocessor.fit_transform(X_train)
    X_val_ready = preprocessor.transform(X_val)

    print("\n--- PIPELINE RESULTS ---")

    print("Train shape:", X_train_ready.shape)
    print("Validation shape:", X_val_ready.shape)

    print("Missing train:", np.isnan(X_train_ready).sum())
    print("Missing validation:", np.isnan(X_val_ready).sum())


def main():
    """Execute all preprocessing experiments."""

    datasets = load_splits()

    train_df = datasets["train"]
    val_df = datasets["validation"]

    clean_df, dirty_df = create_dirty_sample(train_df)

    compare_mean_median(clean_df, dirty_df)
    compare_imputation(dirty_df)
    compare_scalers(clean_df)
    run_preprocessing_pipeline(train_df, val_df)

    print("\nPreprocessing experiments completed successfully.")


if __name__ == "__main__":
    main()