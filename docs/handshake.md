# Handshake

This document describes the simple handshake message used by the IoT device management client.

Overview
- The client sends a JSON envelope of shape `{ "type": "handshake", "payload": { ... } }`.
- The `payload` must contain at least `client_id` (string) and `protocol` (string). Optionally `version`.

Schema

```json
{
  "type": "object",
  "properties": {
    "client_id": {"type": "string"},
    "protocol": {"type": "string"},
    "version": {"type": "string"}
  },
  "required": ["client_id", "protocol"]
}
```

Implementation notes
- The code lives in `src/utilities.py`, `src/ws_client.py`, and `src/ui.py`.
- `src/utilities.py` uses `jsonschema` to validate payloads before sending them.

Dependencies
- The test and runtime validation use `jsonschema`. If your environment does not already include it, add `jsonschema` to `requirements.txt`.

Environment variables
- `HANDSHAKE_CLIENT_ID`: default client id used by `initiate_handshake` when none is supplied.
- `HANDSHAKE_PROTOCOL`: default protocol string used in the handshake.
