"""Disallow outbound network activity throughout the offline suite."""

import socket

import pytest


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    attempts = []

    def reject(*args, **kwargs):
        attempts.append(True)
        pytest.fail("Network activity during offline test")

    for target, name in (
        (socket, "getaddrinfo"),
        (socket, "create_connection"),
        (socket.socket, "connect"),
        (socket.socket, "connect_ex"),
    ):
        monkeypatch.setattr(target, name, reject)
    yield
    assert not attempts
