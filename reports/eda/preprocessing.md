# Preprocessing Experiments

## Experiment 1: Mean vs Median

| Statistic | Clean | Dirty |
|---|---:|---:|
| Mean | 1.1271 | 3.6405 |
| Median | 0.7635 | 0.7620 |

The median was less sensitive to the artificial outlier
and missing values than the mean.

## Experiment 2: Imputation Comparison

| Sensor | Mean | Median |
|---|---:|---:|
| SD_front | 3.6405 | 0.762 |
| SD_left | 0.4656 | 0.467 |
| SD_right | 2.1971 | 2.318 |
| SD_back | 0.4523 | 0.453 |

Median imputation successfully replaced the missing values.
Imputation did not remove the artificial outlier.

## Experiment 3: Scaler Comparison

| Scaler | Clean | With Outlier | Difference |
|---|---:|---:|---:|
| StandardScaler | 0.8171 | -0.1915 | 1.0086 |
| MinMaxScaler | 0.8060 | 0.0158 | 0.7902 |
| RobustScaler | 0.7917 | 0.7917 | 0.0000 |

RobustScaler was less sensitive to the artificial outlier
in this controlled experiment.

## Experiment 4: Preprocessing Pipeline

| Metric | Result |
|---|---:|
| Training samples | 3273 |
| Validation samples | 1073 |
| Numerical features | 4 |
| Remaining training missing values | 0 |
| Remaining validation missing values | 0 |

The pipeline was fitted only on training data.
Validation data was transformed using learned training statistics.

## Limitations

The missing values and outlier were artificially introduced
for educational purposes. These experiments do not demonstrate
real-world sensor fault detection performance.