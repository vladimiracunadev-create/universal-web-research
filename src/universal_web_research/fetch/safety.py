import ipaddress
import socket
from urllib.parse import urlsplit


class UnsafeUrlError(ValueError):
    pass


def validate_public_http_url(url: str) -> None:
    parts = urlsplit(url)
    if parts.scheme not in {"http", "https"}:
        raise UnsafeUrlError("Only http/https URLs are allowed.")
    if not parts.hostname:
        raise UnsafeUrlError("URL must include a hostname.")

    host = parts.hostname.lower()
    if host in {"localhost", "localhost.localdomain"}:
        raise UnsafeUrlError("Localhost is blocked.")

    try:
        addresses = socket.getaddrinfo(host, None)
    except socket.gaierror as exc:
        raise UnsafeUrlError("Hostname could not be resolved.") from exc

    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])
        # is_global also rejects private, link-local and CGNAT (100.64/10) ranges.
        if not ip.is_global or ip.is_multicast or ip.is_reserved:
            raise UnsafeUrlError(f"Blocked destination address: {ip}")
