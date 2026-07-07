# EU Cohesion Funds in Spain — Execution Dashboard

A data analysis portfolio project tracking the execution of EU Cohesion
Funds (ERDF/FEDER and ESF+/FSE+) in Spain. It combines public execution
data with exploratory analysis and a dashboard to visualize how funds
are allocated and spent across regions and operational programmes.

## Project structure

```
.
├── data/
│   ├── raw/            # Original, unmodified source data (not versioned)
│   └── processed/      # Cleaned/transformed data ready for analysis (not versioned)
├── notebooks/          # Jupyter notebooks for exploration and analysis
├── src/                # Python scripts (data download, cleaning, processing)
├── config/             # Configuration files (e.g. data source settings)
├── dashboard/
│   └── screenshots/    # Dashboard preview images
├── insights/           # Written findings and analysis summaries
├── environment.yml     # Conda environment definition
└── requirements.txt    # Pip equivalent of the conda environment
```

## Setup

This project uses a dedicated conda environment named `eu-funds`.

1. Create the environment from `environment.yml`:
   ```
   conda env create -f environment.yml
   ```
2. Activate it:
   ```
   conda activate eu-funds
   ```
3. Launch Jupyter:
   ```
   jupyter notebook
   ```

If you prefer pip instead of conda, install dependencies with:
```
pip install -r requirements.txt
```

## Status

🚧 Work in progress — this project is under active development as part of
a Business Analytics portfolio.
