"""Load configuration at runtime, preferring mounted files."""
import os
from pathlib import Path

def get_secret(name, required=False):
    path = os.getenv(name + "_FILE")
    if path:
        value = Path(path).read_text(encoding="utf-8").strip()
    else:
        value = os.getenv(name, "").strip()
        if (value and name.endswith("PRIVATE_KEY") and
                os.getenv("ENVIRONMENT", "").lower() in ("production", "prod") and
                os.getenv("ALLOW_ENV_WALLET_KEYS", "").lower() != "true"):
            raise RuntimeError(f"{name} must be mounted as a file")
    if required and not value:
        raise RuntimeError(f"Missing {name}")
    return value or None
