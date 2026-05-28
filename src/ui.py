import os
from .ws_client import WSClient
from .utilities import build_handshake


def initiate_handshake(client: WSClient, client_id: str = None) -> str:
    """Build and send a handshake using provided `client`.

    Reads default protocol from `HANDSHAKE_PROTOCOL` env var.
    Returns the serialized message returned by the underlying client.
    """
    if client_id is None:
        client_id = os.getenv("HANDSHAKE_CLIENT_ID", "anonymous-client")

    protocol = os.getenv("HANDSHAKE_PROTOCOL", "iot-protocol")
    payload = build_handshake(client_id=client_id, protocol=protocol)
    return client.send_handshake(payload)


def main():
    client = WSClient()
    msg = initiate_handshake(client)
    print("sent:", msg)

if __name__ == "__main__":
    main()
