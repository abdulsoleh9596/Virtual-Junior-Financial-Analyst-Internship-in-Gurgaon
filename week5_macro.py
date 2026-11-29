import pandas as pd

# Maruti Suzuki India Limited - Macroeconomic Sensitivity Modeling (INR Crores)
base_rev = 140933
base_pat = 13209

scenarios = pd.DataFrame({
    'Scenario': [
        'Base Case (GDP 6.8%, CPI 4.5%, Repo 6.50%, USD/INR 83.5)',
        'Bull Case (GDP 7.5%, CPI 3.8%, Repo 5.75%, USD/INR 82.0)',
        'Bear Case (GDP 5.5%, CPI 6.2%, Repo 7.25%, USD/INR 86.5)'
    ],
    'Projected_Revenue_Cr': [round(base_rev * 1.09), round(base_rev * 1.14), round(base_rev * 1.03)],
    'Projected_EBITDA_Margin_Pct': [11.8, 12.9, 10.1],
    'Projected_PAT_Cr': [round(base_pat * 1.11), round(base_pat * 1.22), round(base_pat * 0.94)]
})

print("=== MARUTI SUZUKI MACROECONOMIC SCENARIO ANALYSIS ===")
print(scenarios.to_string(index=False))
