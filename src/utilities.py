import json
from jsonschema import validate, ValidationError

HANDSHAKE_SCHEMA = {
    "type": "object",
    "properties": {
        "client_id": {"type": "string"},
        "protocol": {"type": "string"},
        "version": {"type": "string"}
    },
    "required": ["client_id", "protocol"],
    "additionalProperties": False
}


def build_handshake(client_id: str, protocol: str = "iot-protocol", version: str = "1.0") -> dict:
    """Construct a handshake payload.

    Minimal, serializable dict used by the client to initiate a handshake.
    """
    return {"client_id": client_id, "protocol": protocol, "version": version}


def validate_handshake(payload: dict) -> None:
    """Validate handshake payload against schema.

    Raises ValueError on invalid payload.
    """
    try:
        validate(instance=payload, schema=HANDSHAKE_SCHEMA)
    except ValidationError as e:
        raise ValueError(f"Invalid handshake payload: {e.message}")


def handshake_to_json(payload: dict) -> str:
    """Return JSON string for handshake envelope used on the wire."""
    return json.dumps({"type": "handshake", "payload": payload})
