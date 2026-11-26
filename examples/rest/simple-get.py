# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from massive import RESTClient
from massive.rest import models

client = RESTClient()

aggs = client.get_aggs(
    "AAPL",
    1,
    "day",
    "2022-04-04",
    "2022-04-04",
)
print(aggs)
