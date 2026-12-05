# Car Price Predictor

## What it does
Predicts used car prices based on age and kilometers driven.

## How it works
- Linear Regression model trained on 500 synthetic cars
- Inputs: age (years), km driven
- Output: estimated price in USD

## Results
- MAE: $998 (average error)
- R²: 0.976 (explains 97.6% of price variation)

## How to run
pip install -r requirements.txt
python train.py        # trains the model
python predict.py      # predicts a new car's price

## What I learned
- Full ML pipeline: data → train/test split → train → evaluate
- How Linear Regression finds coefficients from data
- Why MAE and R² matter
- How to save/load a model with joblib