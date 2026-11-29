import numpy as np
import pandas as pd

# 500 kW Commercial Solar Rooftop Project (Gurgaon) - 8-Year DCF Model (INR)
capex = 22500000  # INR 2,25,00,000
years = list(range(1, 9))
units_gen = [round(750000 * ((1 - 0.005) ** i)) for i in range(8)]
tariff = [round(7.50 * ((1 + 0.03) ** i), 2) for i in range(8)]
rev = [round(u * t) for u, t in zip(units_gen, tariff)]
om_cost = [round(450000 * (1.05 ** i)) for i in range(8)]
ebitda = [r - o for r, o in zip(rev, om_cost)]
depr = [round(capex / 8)] * 8
ebt = [eb - d for eb, d in zip(ebitda, depr)]
tax = [max(0, round(e * 0.25)) for e in ebt]
fcf = [eb - tx for eb, tx in zip(ebitda, tax)]

wacc = 0.10
npv = -capex + sum(cf / ((1 + wacc) ** t) for t, cf in enumerate(fcf, 1))
cashflows = [-capex] + fcf
roots = np.roots(cashflows[::-1])
pos_roots = [r for r in roots[np.isreal(roots)].real if r > 0]
irr = ((1 / pos_roots[0]) - 1) * 100

df_dcf = pd.DataFrame({
    'Year': years, 'Units_kWh': units_gen, 'Tariff_INR': tariff,
    'Revenue': rev, 'O&M': om_cost, 'EBITDA': ebitda, 'Tax': tax, 'FCF': fcf
})
print("=== 8-YEAR DCF MODEL ===")
print(df_dcf.to_string(index=False))
print(f"\nNPV @ 10% WACC: INR {npv:,.2f}")
print(f"Project IRR   : {irr:.2f}%")
