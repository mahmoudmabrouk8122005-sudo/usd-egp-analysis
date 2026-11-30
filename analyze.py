import pandas as pd

df = pd.read_csv("usd_egp.csv", index_col="Date", parse_dates=True)
price = df["Close"]

print("First date:", price.index.min().date())
print("Last date:", price.index.max().date())
print("Start price:", round(price.iloc[0], 2))
print("Latest price:", round(price.iloc[-1], 2))
print("Highest price:", round(price.max(), 2), "on", price.idxmax().date())
print("Lowest price:", round(price.min(), 2), "on", price.idxmin().date())
print("Average price:", round(price.mean(), 2))
change = (price.iloc[-1] / price.iloc[0] - 1) * 100
print("Total change:", round(change, 1), "%")
import matplotlib.pyplot as plt

ma = price.rolling(30).mean()

plt.figure(figsize=(10, 5))
plt.plot(price.index, price, label="Daily close", linewidth=1)
plt.plot(ma.index, ma, label="30-day moving average", linewidth=2)
plt.title("USD/EGP Exchange Rate (5 years) - Mahmoud Mabrouk")
plt.xlabel("Date")
plt.ylabel("EGP per 1 USD")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("usd_egp_chart.png", dpi=150)
print("Chart saved: usd_egp_chart.png")
from sklearn.linear_model import LinearRegression
import numpy as np

days = np.arange(len(price)).reshape(-1, 1)
model = LinearRegression().fit(days, price.values)

future = np.arange(len(price), len(price) + 90).reshape(-1, 1)
forecast = model.predict(future)

print("Trend: +", round(model.coef_[0] * 30, 2), "EGP per 30 days")
print("Linear forecast in 90 days:", round(forecast[-1], 2))