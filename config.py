# config.py - NQ CALLS Bot credentials
# ======================================
# Required environment variables:
#   TELEGRAM_BOT_TOKEN  (legacy name TELEGRAM_TOKEN is still accepted)
#   TELEGRAM_CHAT_ID    (legacy name CHAT_ID is still accepted)
# On Railway: set them in the service Variables tab.
# Locally: put them in a git-ignored .env file in this directory.
# There are no fallback values.

import os
from pathlib import Path


def _load_dotenv(path=None):
    """Load KEY=value lines from a local .env. Existing environment variables win."""
    env_path = Path(path) if path else Path(__file__).resolve().parent / ".env"
    if not env_path.is_file():
        return
    try:
        lines = env_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return
    for raw in lines:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()
        if "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        if not key or key in os.environ:
            continue
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
            value = value[1:-1]
        os.environ[key] = value


def _env_first(*names):
    for name in names:
        value = os.environ.get(name)
        if value is not None and str(value).strip():
            return str(value).strip()
    return ""


def _require(*names):
    value = _env_first(*names)
    if value:
        return value
    if len(names) == 1:
        detail = names[0]
    else:
        detail = "%s (legacy name %s is also accepted)" % (names[0], names[1])
    raise RuntimeError("Missing required environment variable: %s" % detail)


def _parse_chat_id(raw):
    body = raw[1:] if raw.startswith("-") else raw
    if not body.isdigit():
        raise RuntimeError(
            "TELEGRAM_CHAT_ID (or legacy CHAT_ID) must be an integer chat id"
        )
    return int(raw)


_load_dotenv()

TELEGRAM_TOKEN = _require("TELEGRAM_BOT_TOKEN", "TELEGRAM_TOKEN")
CHAT_ID = _parse_chat_id(_require("TELEGRAM_CHAT_ID", "CHAT_ID"))
