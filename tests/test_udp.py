"""Verify that a UDP payload reaches the server."""

import pytest

from transport.udp import send_payload, udp_receiver


@pytest.fixture(name="udp_server", scope="function")
def _start_udp_server():
    """Keep the UDP server open for the duration of the test."""
    with udp_receiver() as server:
        yield server


@pytest.mark.entry
def test_sends_payload_over_udp(udp_server):
    """Check that the server receives the exact bytes sent by the client."""
    payload = b"radar reading"

    send_payload(payload, udp_server.getsockname())
    received_payload, _ = udp_server.recvfrom(65535)
    assert received_payload == payload
