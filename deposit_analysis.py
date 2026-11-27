import pandas as pd
import numpy as np

# Oylik USD/UZS valyuta kursi va bank depozit stavkalari bo'yicha ma'lumotlar
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'USD_UZS_Rate': list((12450, 12520, 12610, 12680, 12740, 12800)),
    'UZS_Deposit_Annual_Pct': list((22.0, 22.0, 21.5, 21.5, 21.0, 21.0)),
    'USD_Deposit_Annual_Pct': list((6.0, 6.0, 5.5, 5.5, 5.5, 5.0))
}

df = pd.DataFrame(data)

# Oylik kurs o'zgarishi (%) va 10,000 USD ekvivalentidagi depozit daromadi
df['Monthly_Rate_Change_Pct'] = df['USD_UZS_Rate'].pct_change().fillna(0).mul(100).round(2)

initial_usd = 10000
uzs_start = initial_usd * df['USD_UZS_Rate'].iloc[0]
uzs_end = uzs_start * (1 + (df['UZS_Deposit_Annual_Pct'].mean() / 100) * 0.5)
uzs_to_usd_end = uzs_end / df['USD_UZS_Rate'].iloc[-1]

usd_end = initial_usd * (1 + (df['USD_Deposit_Annual_Pct'].mean() / 100) * 0.5)

print("6-Month Currency & Deposit Summary:")
print(df[['Month', 'USD_UZS_Rate', 'Monthly_Rate_Change_Pct']])
print(f"\nAverage USD/UZS Rate: {np.mean(df['USD_UZS_Rate']):.2f} UZS")
print(f"6-Month Return on $10,000 in UZS Deposit (converted back): ${uzs_to_usd_end:.2f}")
print(f"6-Month Return on $10,000 in USD Deposit: ${usd_end:.2f}")
