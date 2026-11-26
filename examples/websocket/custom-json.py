# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from massive import WebSocketClient
from massive.websocket.models import WebSocketMessage
from typing import List

# type: ignore
import orjson

c = WebSocketClient(subscriptions=["T.*"], custom_json=orjson)


def handle_msg(msgs: List[WebSocketMessage]):
    for m in msgs:
        print(m)


c.run(handle_msg)
