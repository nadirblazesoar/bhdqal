# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from massive import RESTClient

# docs
# https://massive.com/docs/stocks/get_v1_related-companies__ticker

# client = RESTClient("XXXXXX") # hardcoded api_key is used
client = RESTClient()  # MASSIVE_API_KEY environment variable is used

related_companies = client.get_related_companies("AAPL")
print(related_companies)
