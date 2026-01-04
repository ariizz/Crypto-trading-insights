# Data Science Analysis: Market Sentiment vs. Trader Behavior

[![Colab Notebook](https://img.shields.io/badge/Google%20Colab-Project%20Notebook-orange?logo=googlecolab)](https://colab.research.google.com/drive/17h-LwtV8E63kO-9lfbOn0nEAfbVWU6s8?usp=sharing)

## 📌 Project Overview
This project explores and analyzes the dynamic relationship between **market sentiment** and **on-chain trader behavior**[cite: 31]. [cite_start]By integrating Bitcoin Market Sentiment data (Fear & Greed Index) with historical trade execution data from the Hyperliquid decentralized exchange, this research identifies patterns in risk management, profitability, and volume distribution across different psychological regimes[cite: 33, 35, 38].

---

## 📊 Key Insights & Visualizations

### 1. Volume Distribution by Sentiment
Analysis shows a massive concentration of activity during high-stress periods. **Fear** accounts for **79.9%** of the total trading volume, suggesting that market volatility during pessimistic phases is the primary driver of exchange liquidity.

![Total Trading Volume Distribution](outputs/volume_distribution.png)

### 2. Profitability Analysis
The highest average profitability is observed during **Greed** regimes (Mean Closed PnL ~88). Notably, profitability significantly drops during **Extreme Greed**, indicating that traders often overextend positions at local market peaks, leading to diminished returns.

![Average Trader PnL by Sentiment](outputs/pnl_by_sentiment.png)

### 3. Leverage and Risk Profile
While leverage is generally controlled, the **Fear** sentiment triggers extreme outliers in leverage usage. This suggests a "high-stakes" behavior among a subset of traders attempting to catch sharp market reversals with aggressive positioning.

![Distribution of Trader Leverage](outputs/leverage_vs_sentiment.png)

### 4. Correlation Heatmap
A positive correlation of **0.19** between **Execution Price** and **Size USD** suggests that as market prices increase, traders tend to increase their position sizes, confirming momentum-following behavior.

![Correlation Heatmap](outputs/correlation_heatmap.png)

---
## 🛠️ Setup & Usage

### **Accessing the Analysis**
The complete research logic, data processing pipeline, and visualization code are contained in the primary **Google Colab Notebook**. 
* **Link:** [View Project on Google Colab](https://colab.research.google.com/drive/17h-LwtV8E63kO-9lfbOn0nEAfbVWU6s8?usp=sharing)
* **Access:** Set to "Anyone with the link can view" to ensure seamless review.

### **Data Processing**
To ensure high-fidelity analysis, the following preprocessing steps were implemented:
* **Storage:** Raw datasets are strictly maintained in the `csv_files/` directory as per submission guidelines.
* **Temporal Alignment:** Transactional timestamps (trade-by-trade) were normalized into daily sentiment windows. This allows for an accurate merge between high-frequency Hyperliquid data and daily Bitcoin Fear & Greed indices.
* **Cleaning:** Handled missing values and standardized data types for metrics like `closedPnL` and `leverage` to prevent statistical skewing.

### **Execution Requirements**
Before running the notebook, ensure your environment has the following standard data science dependencies installed:
```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

## 📂 Standardized Directory Structure
[cite_start]This repository strictly follows the required submission format[cite: 4, 7]:

```text
ds_Ayush_Mishra/
├── notebook_1.ipynb       # Main analysis performed in Google Colab [cite: 9, 10]
├── notebook_1.py          # python code to run locally
├── csv_files/             # Raw and processed datasets [cite: 15, 22]
├── outputs/               # Visual graphs and EDA results (.png/.jpg) [cite: 17, 23]
├── ds_report.pdf          # Final summarized insights and strategic report [cite: 19, 25]
└── README.md              # Project instructions and documentation [cite: 20, 21]

