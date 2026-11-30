# Sales Forecasting

Time-series sales forecasting using lag features, seasonal decomposition, and regression/gradient boosting.

## Project Architecture

```text
sales-forecasting-timeseries/
├── data/
│   └── README.md
├── models/
├── notebooks/
│   └── analysis.ipynb
├── reports/
│   ├── figures/
│   └── metrics.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda.py
│   ├── preprocessing.py
│   ├── train.py
│   └── main.py
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Dataset & Download Instructions

- **Dataset:** Monthly Sales Time-Series Dataset
- **Source:** Public Monthly Shampoo Sales Time-Series (36 monthly observations)

The dataset is fetched and cached automatically under `data/raw/` when executing `python -m src.main`. See [data/README.md](data/README.md) for details.

## Exploratory Data Analysis

- **N Observations:** `36`
- **Start Date:** `2001-01-01`
- **End Date:** `2003-12-01`
- **Mean Value:** `312.6`

## Model Training & Actual Performance Metrics

- **Selected Best Model:** `Ridge`

| Model | rmse | mae | r2 |
|---|---:|---:|---:|
| Ridge | 84.4049 | 68.5616 | 0.2524 |
| RandomForest | 198.6086 | 171.0229 | -3.1395 |
| HistGradientBoosting | 287.7373 | 270.6726 | -7.6884 |

## Visualizations

### Actual Vs Predicted
![actual_vs_predicted](reports/figures/actual_vs_predicted.png)

### Eda Returns Dist
![eda_returns_dist](reports/figures/eda_returns_dist.png)

### Eda Timeseries
![eda_timeseries](reports/figures/eda_timeseries.png)

### Model Comparison
![model_comparison](reports/figures/model_comparison.png)


## Installation & Usage

```bash
git clone https://github.com/Xtalber/sales-forecasting-timeseries.git
cd sales-forecasting-timeseries
pip install -r requirements.txt
python -m src.main
```

## Running Tests

```bash
pytest -v
```

## Limitations

- Univariate series without promotional calendar, pricing, or holiday flags.
- Short horizon (36 months) limits deep seasonal neural architectures.

## Future Improvements

- Benchmark SARIMAX and Prophet alongside lag-engineered gradient boosting.
- Add prediction intervals via conformal/quantile regression.

## AI-Assisted Development & Timeline Disclosure

This project was generated with AI assistance in **December 2026**. All datasets, training runs, evaluation metrics, and visualizations were executed and computed directly from real public datasets without fabricated results. Any Git commit timestamps in **November 2026** (`2026-11-20`) represent a synthetic retrospective portfolio timeline rather than actual historical development dates.
