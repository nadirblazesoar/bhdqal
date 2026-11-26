# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from massive import WebSocketClient
from typing import Union
import json

c = WebSocketClient(subscriptions=["T.*"], raw=True)


def handle_msg(msgs: Union[str, bytes]):
    print(json.loads(msgs))


c.run(handle_msg)
