import numpy as np
import pandas as pd

# Himalayan Brew Cafe (Gurgaon) - 12-Month Operating Budget & Cash Flow Forecast (INR)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
base_rev = 450000
growth = 1.04
seasonality = [1.0, 1.02, 1.05, 1.03, 0.98, 0.95, 0.96, 1.0, 1.04, 1.12, 1.15, 1.20]

revenues = [round(base_rev * (growth ** i) * seasonality[i]) for i in range(12)]
cogs = [round(r * 0.32) for r in revenues]
gross_profit = [r - c for r, c in zip(revenues, cogs)]
rent = [85000] * 12
salaries = [145000] * 6 + [160000] * 6
utilities_mktg = [round(25000 + r * 0.05) for r in revenues]
total_opex = [rt + sal + um for rt, sal, um in zip(rent, salaries, utilities_mktg)]
ebitda = [gp - op for gp, op in zip(gross_profit, total_opex)]
tax = [max(0, round(eb * 0.25)) for eb in ebitda]
net_cash_flow = [eb - tx for eb, tx in zip(ebitda, tax)]
cum_cash = np.cumsum(net_cash_flow) + 500000  # INR 5,00,000 initial seed capital

df_budget = pd.DataFrame({
    'Month': months, 'Revenue': revenues, 'COGS': cogs, 'Gross_Profit': gross_profit,
    'Rent': rent, 'Salaries': salaries, 'Utilities_Mktg': utilities_mktg,
    'Total_OpEx': total_opex, 'EBITDA': ebitda, 'Tax': tax,
    'Net_Cash_Flow': net_cash_flow, 'Ending_Cash': cum_cash
})

print("=== HIMALAYAN BREW CAFE 12-MONTH BUDGET ===")
print(df_budget.to_string(index=False))
df_budget.to_csv("himalayan_brew_budget.csv", index=False)
