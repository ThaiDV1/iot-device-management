from datetime import datetime
import os
import json


DEFAULT_COMMANDS = [
    {
        "name": "Ping",
        "payload": {
            "action": "ping",
            "timestamp": "2026-03-27T12:00:00Z",
        },
    },
    {
        "name": "Login",
        "payload": {
            "action": "login",
            "username": "demo_user",
            "token": "replace-me",
        },
    },
    {
        "name": "Subscribe",
        "payload": {
            "action": "subscribe",
            "channel": "events",
        },
    },
    {
        "name": "Echo",
        "payload": {
            "action": "echo",
            "message": "hello from tkinter client",
        },
    },
    {
        "name": "HTTP POST sample",
        "payload": {
            "method": "POST",
            "path": "/api/commands",
            "headers": {
                "Content-Type": "application/json",
            },
            "body": {
                "action": "status",
            },
            "timeout": 10,
        },
    },
]


class AppLogger:
    def __init__(self, callback) -> None:
        self.callback = callback

    def log(self, message: str) -> None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.callback(f"[{timestamp}] {message}\n")


# Handshake schema (informational) and helper functions
HANDSHAKE_SCHEMA = {
    "type": "object",
    "required": ["type", "client_id", "capabilities", "timestamp"],
    "properties": {
        "type": {"const": "handshake"},
        "client_id": {"type": "string"},
        "capabilities": {
            "type": "object",
            "properties": {
                "features": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["features"],
        },
        "timestamp": {"type": "string"},
    },
}


def build_handshake_message(config: dict) -> dict:
    """Build a handshake message using provided config or environment vars."""
    client_id = None
    capabilities = None
    if config:
        client_id = config.get("CLIENT_ID") or config.get("client_id")
        capabilities = config.get("CLIENT_CAPABILITIES") or config.get("client_capabilities")

    client_id = client_id or os.environ.get("CLIENT_ID", "unknown-client")
    raw_caps = capabilities or os.environ.get("CLIENT_CAPABILITIES", "{\"features\": []}")
    try:
        caps = raw_caps if isinstance(raw_caps, dict) else json.loads(raw_caps)
    except Exception:
        caps = {"features": []}

    return {
        "type": "handshake",
        "client_id": str(client_id),
        "capabilities": caps,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


def validate_handshake_message(msg: dict) -> bool:
    """Simple validation for handshake messages against the lightweight schema above.

    This avoids an external dependency; it checks required keys and basic types.
    """
    if not isinstance(msg, dict):
        return False
    if msg.get("type") != "handshake":
        return False
    if not isinstance(msg.get("client_id"), str):
        return False
    caps = msg.get("capabilities")
    if not isinstance(caps, dict):
        return False
    features = caps.get("features")
    if not isinstance(features, list):
        return False
    if not all(isinstance(f, str) for f in features):
        return False
    if not isinstance(msg.get("timestamp"), str):
        return False
    return True
