# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
from massive import RESTClient

client = RESTClient()

financials = client.get_ticker_details("NFLX")
print(financials)

for i, n in enumerate(client.list_ticker_news("INTC", limit=5)):
    print(i, n)
    if i == 5:
        break
