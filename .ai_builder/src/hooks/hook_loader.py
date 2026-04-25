"""Hook loader: reads entire_hooks.json and exposes the hooks config."""

import json
from pathlib import Path

_HOOKS_FILE = Path(__file__).resolve().parent / "entire_hooks.json"


def load_hooks() -> dict:
    """Return the 'hooks' object from entire_hooks.json.

    Returns an empty dict if the file is missing or malformed.
    """
    try:
        data = json.loads(_HOOKS_FILE.read_text())
        return data.get("hooks", {})
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
