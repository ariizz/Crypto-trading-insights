import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

trader_file = "csv_fies/historical_data.csv"
sentiment_file = "csv_fies/fear_greed_index.csv"

df_trader = pd.read_csv(trader_file)
df_sentiment = pd.read_csv(sentiment_file)

df_trader['timestamp'] = pd.to_datetime(df_trader['Timestamp'], unit='ms')
df_trader['merge_date'] = df_trader['timestamp'].dt.date

df_sentiment["date"] = pd.to_datetime(df_sentiment["date"])
df_sentiment["merge_date"] = df_sentiment["date"].dt.date

merged_df = pd.merge(
    df_trader, 
    df_sentiment[['merge_date', 'classification']], 
    on='merge_date', 
    how='left'
)   

merged_df = merged_df.dropna(subset=["classification"])

output_path = f"outputs/processed_data.csv"
merged_df.to_csv(output_path, index=False)

print(f"Success! Merged data saved to: {output_path}")
print(merged_df[['timestamp', 'Coin', 'classification', 'Closed PnL']].head())

print(merged_df['Coin'].value_counts())

merged_df['leverage'] = merged_df['Size USD'] / merged_df['Start Position'].abs()

# Handle potential infinite values resulting from division by zero
merged_df['leverage'] = merged_df['leverage'].replace([np.inf, -np.inf], np.nan)

# Display the first few rows with the new 'leverage' column
print(merged_df[['Size USD', 'Start Position', 'leverage']].head())

# Now that 'leverage' is defined, we can re-run the boxplot

sns.set(style="whitegrid")
output_folder = f"outputs"

plt.figure(figsize=(10, 6))
sns.boxplot(x='classification', y='leverage', data=merged_df)
plt.title('Distribution of Trader Leverage by Market Sentiment')
plt.savefig(f"{output_folder}/leverage_vs_sentiment.png")
plt.show()

pnl_summary = merged_df.groupby('classification')['Closed PnL'].mean().reset_index()

pnl_summary = merged_df.groupby('classification')['Closed PnL'].mean().reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(x='classification', y='Closed PnL', data=pnl_summary, palette='viridis')
plt.title('Average Trader Profit/Loss (PnL) by Sentiment')
plt.ylabel('Mean Closed PnL')
plt.savefig(f"{output_folder}/pnl_by_sentiment.png")
plt.show()

volume_summary = merged_df.groupby('classification')['Size USD'].sum().reset_index()

plt.figure(figsize=(10, 6))
plt.pie(volume_summary['Size USD'], labels=volume_summary['classification'], autopct='%1.1f%%', startangle=140)
plt.title('Total Trading Volume Distribution')
plt.savefig(f"{output_folder}/volume_distribution.png")
plt.show()

plt.figure(figsize=(10, 8))
corr = merged_df[['leverage', 'Closed PnL', 'Size USD', 'Execution Price']].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap of Trading Metrics')
plt.savefig(f"outputs/correlation_heatmap.png")
plt.show()

print(f"EDA Complete! All charts saved in: outputs")
