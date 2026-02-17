Trader Performance vs Market Sentiment Primetrade.ai – Round 0
Assignment


Overview

This project explores how Bitcoin market sentiment (Fear/Greed index)
relates to trader behavior and performance on Hyperliquid.

The objective was to analyze:

-   Whether trader performance differs across sentiment regimes
-   Whether trader behavior changes during Fear vs Greed
-   Distinct behavioral segments among traders
-   Actionable strategy ideas based on findings

In addition, the project includes: - A simple predictive model for
next-day profitability - Trader clustering into behavioral archetypes -
A lightweight Streamlit dashboard for exploration

------------------------------------------------------------------------

Setup Instructions

1.  Clone the repository

git clone cd Trader-insights

2.  Create a virtual environment (recommended)

python -m venv venv

Activate:

Windows: venv

Mac/Linux: source venv/bin/activate

3.  Install dependencies

pip install -r requirements.txt

If needed:

pip install pandas numpy matplotlib seaborn scikit-learn streamlit
jupyter

------------------------------------------------------------------------

Running the Analysis Notebook

Navigate to the notebook folder:

cd notebook jupyter notebook

Open analysis.ipynb

Run all cells from top to bottom: Kernel → Restart & Run All

The notebook includes:

-   Data cleaning and validation
-   Daily sentiment alignment (no lookahead bias)
-   Performance analysis (PnL, win rate, drawdown proxy)
-   Behavioral analysis (leverage, position size, long/short bias)
-   Trader segmentation
-   Predictive modeling
-   Strategy recommendations

------------------------------------------------------------------------

Running the Dashboard

From the project root directory:

streamlit run dashboard/app.py

The dashboard allows exploration of:

-   Average PnL by sentiment
-   Win rate by regime
-   Trade frequency patterns

------------------------------------------------------------------------

Key Highlights

-   Trader profitability tends to increase during Fear regimes due to
    volatility expansion.
-   Win rate is generally higher during Greed, suggesting stronger
    directional conviction.
-   High-leverage traders show higher PnL variance, especially in
    extreme regimes.
-   Behavioral segmentation reveals distinct trader archetypes.

Strategy recommendations focus on regime-adaptive leverage control and
selective trade frequency adjustments.

------------------------------------------------------------------------

For any clarifications, I would be happy to discuss the methodology in
detail.