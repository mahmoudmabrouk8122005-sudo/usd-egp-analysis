import yfinance as yf

data = yf.download("USDEGP=X", period="5y", interval="1d")
data.columns = data.columns.get_level_values(0)
data.to_csv("usd_egp.csv")

print(data.head())
print("Rows:", len(data))