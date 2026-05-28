import json

class WSClient:
    """Lightweight WebSocket client shim for testing/handshake.

    This implementation keeps sent messages in-memory in `sent_messages`.
    Replace `send` body with a real WebSocket send when integrating.
    """

    def __init__(self):
        self.sent_messages = []

    def send(self, payload: dict) -> str:
        """Serialize and send a payload (placeholder).

        Returns the serialized message for test assertions.
        """
        message = json.dumps(payload)
        # In a real client, this is where you'd call websocket.send(message)
        self.sent_messages.append(message)
        return message

    def send_handshake(self, payload: dict) -> str:
        """Send a handshake envelope after validating the payload.

        Validation uses `src.utilities.validate_handshake`.
        """
        from .utilities import validate_handshake, handshake_to_json

        validate_handshake(payload)
        # Use handshake_to_json to create a consistent envelope
        envelope = {"type": "handshake", "payload": payload}
        return self.send(envelope)
