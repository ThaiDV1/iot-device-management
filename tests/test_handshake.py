import json
import pytest

from src.ws_client import WSClient
from src.ui import initiate_handshake
from src.utilities import build_handshake, validate_handshake


def test_build_and_validate_handshake():
    payload = build_handshake(client_id="test-client", protocol="test-proto", version="0.1")
    # Should not raise
    validate_handshake(payload)
    assert payload["client_id"] == "test-client"


def test_send_handshake_via_client():
    client = WSClient()
    serialized = initiate_handshake(client, client_id="unit-client")

    # The client stores sent_messages as JSON strings
    assert len(client.sent_messages) == 1
    msg = json.loads(client.sent_messages[0])
    assert msg["type"] == "handshake"
    assert msg["payload"]["client_id"] == "unit-client"


def test_validate_rejects_bad_handshake():
    bad = {"client_id": 123, "protocol": True}
    with pytest.raises(ValueError):
        validate_handshake(bad)


def test_initiate_uses_env(monkeypatch):
    client = WSClient()
    monkeypatch.setenv("HANDSHAKE_CLIENT_ID", "env-client")
    monkeypatch.setenv("HANDSHAKE_PROTOCOL", "env-proto")
    initiate_handshake(client)
    msg = json.loads(client.sent_messages[-1])
    assert msg["payload"]["client_id"] == "env-client"
    assert msg["payload"]["protocol"] == "env-proto"
