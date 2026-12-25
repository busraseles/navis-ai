# NAVIS AI

Machine Learning for Autonomous Robotic Navigation

## Overview

NAVIS AI is an AI and robotics project focused on learning
robot navigation behavior from real-world sensor data.

The project is being developed incrementally, combining
machine learning, sensor analysis and future ROS 2 and
Gazebo integration.

## Current Progress

### Phase 1 - Data Analysis and Preprocessing

- [x] Real-world robot dataset
- [x] Exploratory data analysis
- [x] Data validation
- [x] Chronological train-validation-test split
- [x] Missing value imputation
- [x] Scaler comparison
- [x] Preprocessing pipeline
- [x] Automated data tests

### Upcoming Development

- [ ] Regression models
- [ ] Classification models
- [ ] Model evaluation and hyperparameter tuning
- [ ] Unsupervised learning
- [ ] Sensor anomaly detection
- [ ] Offline inference dashboard
- [ ] ROS 2 and Gazebo integration

## Technologies

- Python 3.11
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Pytest
- Streamlit (planned)
- ROS 2 and Gazebo (planned)

## Dataset

Wall-Following Robot Navigation Dataset from UCI.

- 5,456 real-world robot observations
- 24 ultrasonic sensors
- 4 robot movement classes

[Dataset Documentation](data/README.md)

## Exploratory Data Analysis

### Sensor Distributions

![Histogram](reports/eda/sensor_histograms.png)

### Sensor Boxplots

![Boxplot](reports/eda/sensor_boxplots.png)

### Correlation Analysis

![Correlation](reports/eda/correlation_matrix.png)

### Temporal Sensor Measurements

![Time Series](reports/eda/sensor_time_series.png)

### Action Distribution

![Action Distribution](reports/eda/action_distribution.png)

## Preprocessing Experiments

[Experiment Results](reports/eda/preprocessing.md)

## Installation

Create and activate a Python virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Download the dataset following `data/README.md`.

## Usage

```bash
python -m notebooks.01_eda
python -m notebooks.02_preprocessing
```

## Testing

```bash
python -m pytest -v
```

Current test results: 6 passed.

## Project Status

Active development.

The current phase focuses on offline data analysis
and preprocessing. Autonomous navigation and simulator
integration have not yet been implemented.

## Author

Büşra Seleş

Computer Engineering | Artificial Intelligence | Robotics