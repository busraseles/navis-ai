# NAVIS AI - Dataset Documentation

## Dataset

- Name: Wall-Following Robot Navigation Data
- Source: UCI Machine Learning Repository
- Robot: SCITOS G5
- Samples: 5456
- Sampling rate: 9 Hz
- License: CC BY 4.0
- Download date: 2026-12-25
- DOI: https://doi.org/10.24432/C57C8W

## Download

https://archive.ics.uci.edu/dataset/194/wall

Download and extract the dataset into `data/raw/`.

## Dataset Files

| File | Features |
|---|---:|
| sensor_readings_2.data | 2 |
| sensor_readings_4.data | 4 |
| sensor_readings_24.data | 24 |

All three files represent the same sampling steps.

## Data Dictionary

| Column | Type | Description |
|---|---|---|
| SD_front | Numerical | Front distance |
| SD_left | Numerical | Left distance |
| SD_right | Numerical | Right distance |
| SD_back | Numerical | Rear distance |
| action | Categorical | Robot movement label |

## Target Classes

- Move-Forward
- Slight-Right-Turn
- Sharp-Right-Turn
- Slight-Left-Turn

## SHA-256 Checksums

### sensor_readings_2.data

901F0027C108917E47EE4E67BEDA95D6E81B598646C05383816DB6905915983D

### sensor_readings_4.data

3E2F8EC98AF5CC66D31B120222F92C0FBFD5033BBC78E50F8EDF74F2E236C9EE

### sensor_readings_24.data

6E9728DEDEF8B35E31BA0BE11AEA85AA53BD248AB33652777DF81B95A4CC8C00

## Data Splitting

Chronological splitting with an 18-sample gap
at each split boundary.

| Dataset | Samples |
|---|---:|
| Training | 3273 |
| Validation | 1073 |
| Test | 1074 |
| Excluded | 36 |

## Limitations

- Sequential observations are not independent.
- The dataset has imbalanced action classes.
- The observations were collected in a limited environment.
- Offline classification performance does not guarantee
  collision-free autonomous navigation.

## Citation

Freire, A., Veloso, M., & Barreto, G. (2009).
Wall-Following Robot Navigation Data.
UCI Machine Learning Repository.
https://doi.org/10.24432/C57C8W