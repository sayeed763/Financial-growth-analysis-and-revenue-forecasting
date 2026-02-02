import pandas as pd

# Load the data we just exported from SQL
df = pd.read_csv('finance_raw.csv')

# Calculate the "Previous Month" value using .shift()
# This moves the revenue column down by one row
df['prev_month_revenue'] = df['revenue'].shift(1)

# Calculate the Percentage Growth %
# Formula: ((Current - Previous) / Previous) * 100
df['growth_pct'] = ((df['revenue'] - df['prev_month_revenue']) / df['prev_month_revenue']) * 100

# Round to 2 decimal places for a clean report
df = df.round(2)

print("--- Financial Growth Report ---")
print(df)

# Save the results for Excel
df.to_csv('finance_final_report.csv', index=False)
