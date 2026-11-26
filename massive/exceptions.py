# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
class AuthError(Exception):
    """
    Empty or invalid API key
    """

    pass


class BadResponse(Exception):
    """
    Non-200 response from API
    """

    pass
