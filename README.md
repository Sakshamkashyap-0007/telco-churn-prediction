# Telco Customer Churn Prediction

ML project predicting customer churn using Logistic Regression and Random Forest models.

## Quick Start

```bash
pip install pandas numpy scikit-learn
python cleaneddata.py      # Clean data
python pred_LR.py          # Logistic Regression: 78.4% accuracy
python pred_RF.py          # Random Forest: 77.1% accuracy
```

## Files

| File | Description |
|------|-------------|
| `cleaneddata.py` | Data cleaning script |
| `pred_LR.py` | Logistic Regression model |
| `pred_RF.py` | Random Forest model |
| `telcodata_cleaned.csv` | Cleaned dataset (7,043 records) |

## Results

- **LR Accuracy:** 78.42% | **RF Accuracy:** 77.08%
- **Top Features:** MonthlyCharges, TotalCharges, tenure
- **Churn Rate:** 26.5% (1,869/7,043 customers)

## Dataset

- 7,043 customers, 21 features
- Demographics, services, charges
- Target: Churn (Yes/No)
