# House Price Prediction Using Machine Learning Models

**Student:** Azan Zarif  
**Roll No:** 10679  
**Program:** BS-AI (Abasyn University)  
**Repository:** `AI-216-10679-Fall-2026` (`LABS/Project`)

## Overview
This project performs regression on the California Housing dataset (`sklearn.datasets.fetch_california_housing`) to predict median house values (`MedHouseVal`). Preprocessing (`StandardScaler` inside a `Pipeline`) and an 80/20 train-test split (`random_state=42`) are kept identical across all three models.

## Models Compared
- **Linear Regression**
- **Random Forest Regressor** (100 trees)
- **Gradient Boosting Regressor**

## Results Summary
Random Forest achieved the highest $R^2$ score (~0.81), followed by Gradient Boosting (~0.78) and Linear Regression (~0.58).

## Folder Contents
- `house_price_prediction.ipynb` — Google Colab notebook with data loading, preprocessing, training, and evaluation
- `model_comparison.png` — Model comparison bar chart ($R^2$ score)
- `README.md` — Project summary and documentation