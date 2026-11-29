import numpy as np
import pandas as pd

# Multi-Asset Indian Investment Portfolio Analysis (INR 10,00,000 Capital)
assets = ['Nifty 50 ETF', 'HDFC Bank', 'TCS', 'Gold ETF', '10Y G-Sec Bond']
weights = np.array([0.30, 0.20, 0.20, 0.15, 0.15])

returns_data = {
    'Nifty 50 ETF':   [0.018, -0.012, 0.024, 0.015, 0.021, -0.008, 0.031, 0.019, -0.015, 0.028, 0.022, 0.016],
    'HDFC Bank':      [0.022, -0.018, 0.030, 0.010, 0.025, -0.015, 0.035, 0.014, -0.020, 0.032, 0.026, 0.018],
    'TCS':            [0.015,  0.008, 0.019, 0.022, 0.012, -0.005, 0.028, 0.025, -0.010, 0.020, 0.018, 0.024],
    'Gold ETF':       [0.009,  0.015, 0.005, 0.011, 0.008,  0.018, -0.004, 0.012, 0.021, 0.007, 0.010, 0.014],
    '10Y G-Sec Bond': [0.006,  0.006, 0.007, 0.006, 0.006,  0.007, 0.006, 0.006, 0.007, 0.006, 0.006, 0.007]
}

df_ret = pd.DataFrame(returns_data)
port_monthly_ret = df_ret.dot(weights)
ann_ret = ((1 + port_monthly_ret).prod() - 1) * 100
ann_vol = port_monthly_ret.std(ddof=1) * np.sqrt(12) * 100
rf = 6.80  # Risk-free rate (%)
sharpe = (ann_ret - rf) / ann_vol

print("=== PORTFOLIO PERFORMANCE & RISK METRICS ===")
for a in assets:
    ar = ((1 + df_ret[a]).prod() - 1) * 100
    av = df_ret[a].std(ddof=1) * np.sqrt(12) * 100
    print(f"{a:16s} | Annual Return: {ar:6.2f}% | Annual Volatility: {av:5.2f}%")

print("-" * 60)
print(f"Portfolio Annual Return : {ann_ret:.2f}%")
print(f"Portfolio Annual Risk   : {ann_vol:.2f}%")
print(f"Portfolio Sharpe Ratio  : {sharpe:.2f}")
