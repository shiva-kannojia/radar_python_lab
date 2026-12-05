"""Send and receive raw UDP datagrams over IPv4."""

import socket
from collections.abc import Iterator
from contextlib import contextmanager


@contextmanager
def udp_receiver(timeout: float = 1.0) -> Iterator[socket.socket]:
    """Open a local UDP receiver and let the OS choose an available port."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as receiver:
        receiver.bind(("127.0.0.1", 0))
        receiver.settimeout(timeout)
        yield receiver


def send_payload(payload: bytes, address: tuple[str, int]) -> None:
    """Send one UDP datagram to the receiver."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
        client.sendto(payload, address)
