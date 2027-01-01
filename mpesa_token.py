import hashlib
import hmac
import os


def callback_token() -> str:
    """Secret carried in the callback URL so only Safaricom's replies are accepted."""
    key = os.environ["SECRET_KEY"].encode()
    return hmac.new(key, b"mpesa-callback", hashlib.sha256).hexdigest()
