# 🚕 Taxi Revenue Hypothesis Analysis

## 📊 Overview
This project explores the relationship between **payment methods (Cash vs Card)** and **revenue generation** in NYC taxi trips.  
The goal is to test whether there is a significant difference in total revenue based on the payment type.

## 🎯 Objective
To perform hypothesis testing and determine whether **cash** or **card** transactions contribute more to overall taxi revenue.

## 🧠 Tools & Technologies
- **Python** (Pandas, Matplotlib, Seaborn)
- **Jupyter Notebook**
- **Statistical Analysis** (Two-sample t-test)
- Dataset: `AB_NYC_2019.csv`

## 🔬 Methodology
1. Cleaned and prepared the taxi trip data.  
2. Grouped and compared revenue by payment method.  
3. Conducted hypothesis testing:
   - **Null Hypothesis (H₀):** There is no significant difference in mean revenue between cash and card payments.  
   - **Alternate Hypothesis (H₁):** There is a significant difference in mean revenue between cash and card payments.
4. Visualized distributions and results.

## 📈 Key Insights
- Computed mean revenues for both payment methods.  
- Calculated p-value and test statistics using `scipy.stats`.  
- Interpreted results to accept or reject the null hypothesis.

## 🧩 Libraries Used
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
