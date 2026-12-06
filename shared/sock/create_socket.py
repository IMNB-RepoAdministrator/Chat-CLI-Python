from __future__ import annotations

import socket

from ..model.model_socket import socket_property


def create_UDPsocket(addr : tuple[str, int]):
    """
    Create UDP socket with essential option.
    
    **NOTE**: This doesn't establish any connection at all, just only create socket.<br>
              You **still** need to do the manual work of connecting and binding.</br>
    """
    
    new_udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)

    new_udp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    new_udp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)

    properties = socket_property("UDP", addr[0], addr[1])
    return (new_udp_socket, properties)


def create_TCPsocket(addr : tuple[str, int]):
    """
    Create TCP socket with essential option.
    
    **NOTE**: This doesn't establish any connection at all, just only create socket.<br>
              You **still** need to do the manual work of connecting and binding.</br>
    """
    
    new_tcp_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP)
    
    new_tcp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    new_tcp_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
    
    properties = socket_property("TCP", addr[0], addr[1])
    return (new_tcp_socket, properties)