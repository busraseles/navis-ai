# NAVIS AI

**AI-Powered Autonomous Robotics and Intelligent Navigation System**

## Overview

NAVIS AI is an AI-powered robotics project focused on intelligent
perception, decision-making and autonomous navigation.

The project aims to integrate machine learning, deep learning,
computer vision, sensor fusion, reinforcement learning and
autonomous robotic control within a modular architecture.

NAVIS AI is being developed incrementally, starting with real-world
robot sensor analysis and progressing toward intelligent robotic
behavior in ROS 2 and Gazebo simulation environments.

## Project Objectives

- Learn navigation behavior from real-world sensor data.
- Develop intelligent perception and decision-making models.
- Detect obstacles and sensor anomalies.
- Analyze temporal sensor measurements.
- Evaluate and compare machine learning algorithms.
- Develop autonomous navigation capabilities.
- Integrate AI models with ROS 2 and Gazebo.
- Build a monitoring and visualization interface.
- Ensure reproducibility, reliability and maintainability.

## Target Architecture

```mermaid
flowchart TD
    A[Robot Sensors] --> B[Data Processing]
    B --> C[Sensor Fusion]
    C --> D[AI Models]
    D --> E[Decision Making]
    E --> F[Safety and Control Layer]
    F --> G[ROS 2 and Gazebo]
    G --> A
    D --> H[Monitoring Dashboard]
    G --> H
```

This diagram represents the planned system architecture.
Not all components have been implemented yet.

## Development Roadmap

| Phase | Module | Status |
|---|---|---|
| 01 | Machine Learning | In Progress |
| 02 | Advanced Machine Learning | Planned |
| 03 | Deep Learning | Planned |
| 04 | Computer Vision | Planned |
| 05 | Time Series and Sensor Fusion | Planned |
| 06 | Reinforcement Learning | Planned |
| 07 | Natural Language Processing | Planned |
| 08 | Large Language Models | Planned |
| 09 | Retrieval-Augmented Generation | Planned |
| 10 | AI Agents | Planned |
| 11 | MLOps | Planned |
| 12 | System Engineering and Integration | Planned |

## Current Progress

### Phase 01 - Machine Learning

#### Day 01 - Data Analysis and Preprocessing

- [x] Python environment configuration
- [x] Modular project structure
- [x] Real-world robot dataset acquisition
- [x] Dataset documentation
- [x] SHA-256 integrity checksums
- [x] Exploratory data analysis
- [x] Data validation
- [x] Chronological data splitting
- [x] Class imbalance analysis
- [x] Missing value imputation
- [x] Outlier sensitivity experiments
- [x] Scaler comparison
- [x] Preprocessing pipeline
- [x] Automated data tests

#### Upcoming Machine Learning Tasks

- [ ] Regression models
- [ ] Robot action classification
- [ ] Model evaluation
- [ ] Hyperparameter optimization
- [ ] Unsupervised learning
- [ ] Dimensionality reduction
- [ ] Sensor anomaly detection
- [ ] Temporal feature engineering
- [ ] Model serialization
- [ ] Offline inference dashboard

## Technologies

### Current Technologies

- Python 3.11
- NumPy
- Pandas
- Scikit-learn
- Matplotlib
- Pytest
- Git and GitHub

### Planned Technologies

- PyTorch
- OpenCV
- Streamlit
- ROS 2
- Gazebo
- ASP.NET Core
- Docker

## Dataset

NAVIS AI currently uses the Wall-Following Robot Navigation
Dataset from the UCI Machine Learning Repository.

| Property | Description |
|---|---|
| Robot | SCITOS G5 |
| Observations | 5,456 |
| Ultrasonic sensors | 24 |
| Sampling rate | 9 Hz |
| Action classes | 4 |
| Dataset license | CC BY 4.0 |

The dataset provides 2-feature, 4-feature and 24-feature
representations of the same sequential observations.

### Robot Actions

- Move-Forward
- Slight-Right-Turn
- Sharp-Right-Turn
- Slight-Left-Turn

[Dataset Documentation](data/README.md)

## Data Splitting Strategy

Sequential observations are divided chronologically to reduce
temporal leakage risks.

An 18-sample gap is applied at each split boundary.

| Dataset | Samples |
|---|---:|
| Training | 3273 |
| Validation | 1073 |
| Test | 1074 |
| Excluded samples | 36 |

## Exploratory Data Analysis

### Sensor Distributions

![Sensor Histograms](reports/eda/sensor_histograms.png)

### Sensor Boxplots

![Sensor Boxplots](reports/eda/sensor_boxplots.png)

### Correlation Analysis

![Correlation Matrix](reports/eda/correlation_matrix.png)

### Temporal Sensor Measurements

![Sensor Time Series](reports/eda/sensor_time_series.png)

### Robot Action Distribution

![Action Distribution](reports/eda/action_distribution.png)

## Preprocessing Experiments

Controlled experiments evaluate the effects of missing values,
artificial outliers and different preprocessing strategies.

- Mean and median comparison
- Missing value imputation
- StandardScaler
- MinMaxScaler
- RobustScaler
- Leakage-aware preprocessing pipeline

[Detailed Experiment Results](reports/eda/preprocessing.md)

## Project Structure

```text
navis-ai/
├── data/
│   ├── README.md
│   └── splits.json
├── notebooks/
│   ├── 01_eda.py
│   └── 02_preprocessing.py
├── reports/
│   └── eda/
├── src/
│   └── data.py
├── tests/
│   └── test_data.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/busraseles/navis-ai.git
cd navis-ai
```

Create and activate a Python virtual environment on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Download the dataset by following the instructions in
[Dataset Documentation](data/README.md).

## Usage

Run exploratory data analysis:

```bash
python -m notebooks.01_eda
```

Run preprocessing experiments:

```bash
python -m notebooks.02_preprocessing
```

## Testing

Run automated data validation tests:

```bash
python -m pytest -v
```

Latest local test results: **6 passed**.

## Reproducibility

The project uses documented dataset sources, SHA-256 checksums,
fixed chronological split boundaries and consistent preprocessing
strategies to support reproducible experiments.

## Limitations

The current implementation focuses on offline sensor data analysis
and preprocessing.

Autonomous control, collision avoidance, sensor fusion and ROS 2
integration are planned capabilities and have not yet been implemented.

Offline model performance alone cannot guarantee safe autonomous
navigation in real-world environments.

## Project Status

**Active Development**

NAVIS AI is being developed as a long-term artificial intelligence
and robotics engineering portfolio project.

## Author

**Büşra Seleş**

Computer Engineering | Artificial Intelligence | Robotics

[GitHub Profile](https://github.com/busraseles)