import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Trader Behavior Dashboard", layout="wide")

st.title("Trader Behavior vs Market Sentiment")

# Load data
fear = pd.read_csv(r"C:\Users\subha\Desktop\Trader-insights\fear_greed_index.csv")
trades = pd.read_csv(r"C:\Users\subha\Desktop\Trader-insights\historical_data.csv")

# Rename columns
fear.rename(columns={'date':'Date','classification':'Classification'}, inplace=True)

trades.rename(columns={
    'Account':'account',
    'Closed PnL':'closedPnL',
    'Side':'side',
    'Timestamp IST':'timestamp'
}, inplace=True)

# Convert dates
fear['Date'] = pd.to_datetime(fear['Date']).dt.date
trades['timestamp'] = pd.to_datetime(trades['timestamp'], errors='coerce')
trades = trades.dropna(subset=['timestamp']).copy()
trades['Date'] = trades['timestamp'].dt.date

# Merge
merged = trades.merge(
    fear[['Date','Classification']],
    on='Date',
    how='inner'
)

merged['win'] = (merged['closedPnL'] > 0).astype(int)

# Aggregate
daily = merged.groupby(['Date','Classification']).agg(
    avg_pnl=('closedPnL','mean'),
    trade_count=('closedPnL','count'),
    win_rate=('win','mean')
).reset_index()

summary = daily.groupby('Classification').mean(numeric_only=True)


# Charts Section


st.header("Average Daily PnL by Sentiment")

fig1, ax1 = plt.subplots()
summary['avg_pnl'].plot(kind='bar', ax=ax1)
ax1.set_ylabel("Average PnL")
st.pyplot(fig1)

st.header("Win Rate by Sentiment")

fig2, ax2 = plt.subplots()
summary['win_rate'].plot(kind='bar', ax=ax2)
ax2.set_ylabel("Win Rate")
st.pyplot(fig2)

st.header("Trade Count by Sentiment")

fig3, ax3 = plt.subplots()
summary['trade_count'].plot(kind='bar', ax=ax3)
ax3.set_ylabel("Trade Count")
st.pyplot(fig3)
