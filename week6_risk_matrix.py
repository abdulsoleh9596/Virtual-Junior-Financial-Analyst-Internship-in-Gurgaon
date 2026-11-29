import pandas as pd

# SwiftCart Logistics Pvt. Ltd. (Gurgaon) - Enterprise Risk Register & EMV Quantification
risks = pd.DataFrame({
    'Risk_ID': ['R1', 'R2', 'R3', 'R4', 'R5', 'R6'],
    'Category': ['Financial', 'Financial', 'Operational', 'Technological', 'Regulatory', 'Strategic'],
    'Risk_Event': [
        'Fuel Price Surge (>15%)', 'Client Receivable Default',
        'Fleet Breakdown & Driver Attrition', 'Route Optimization Server Downtime',
        'EV Mandate & Emission Norms', 'Aggressive Quick-Commerce Pricing'
    ],
    'Likelihood': [4, 3, 4, 2, 3, 4],
    'Impact': [4, 5, 4, 5, 3, 4],
    'Gross_Loss_INR_Lakhs': [18.5, 24.0, 15.0, 12.0, 10.0, 20.0]
})

risks['Risk_Score'] = risks['Likelihood'] * risks['Impact']
risks['Expected_Loss_INR_Lakhs'] = (risks['Likelihood'] / 5.0) * risks['Gross_Loss_INR_Lakhs']

print("=== SWIFTCART LOGISTICS RISK MATRIX ===")
print(risks.to_string(index=False))
print(f"\nTotal Expected Annual Risk Exposure: INR {risks['Expected_Loss_INR_Lakhs'].sum():.2f} Lakhs")
