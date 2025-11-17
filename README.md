### Assignment

# Sea Level Predictor

This is the boilerplate for the Sea Level Predictor project. Instructions for building your project can be found at https://www.freecodecamp.org/learn/data-analysis-with-python/data-analysis-with-python-projects/sea-level-predictor

## Dataset

You will need the EPA sea level dataset file `epa-sea-level.csv`.

Download it from the freeCodeCamp project page or GitHub repository.

## Requirements

- Python 3.x
- pandas
- matplotlib
- scipy
- numpy

Install requirements:

```bash
pip install pandas matplotlib scipy numpy
```

## Usage

Run the main file:

```bash
python3 main.py
```

This will generate a visualization:

- `sea_level_plot.png` - Scatter plot with two lines of best fit predicting sea level through 2050

## Project Structure

- `sea_level_predictor.py` - Main prediction and visualization function
- `main.py` - Test and run the predictor
- `test_module.py` - Unit tests
- `epa-sea-level.csv` - Dataset file (must be downloaded)

## What It Does

1. **Imports EPA sea level data** from 1880 to 2013
2. **Creates scatter plot** of historical sea level changes
3. **Fits first line** using all data (1880-2013) and extends to 2050
4. **Fits second line** using recent data (2000-2013) and extends to 2050
5. **Compares predictions** to show accelerating sea level rise

## Key Findings

The visualization shows:

- Historical sea level rise since 1880
- Two different predictions for 2050:
  - Using all historical data
  - Using only recent data (shows faster rise rate)
- The difference illustrates accelerating sea level rise in recent decades
