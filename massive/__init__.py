# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from .rest import RESTClient
from .rest.base import version, version_number
from .websocket import WebSocketClient
from .exceptions import *

__version__ = version_number
