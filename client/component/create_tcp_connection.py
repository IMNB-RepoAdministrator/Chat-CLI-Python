from __future__ import annotations

from shared.sock.create_socket import create_TCPsocket


def create_tcp_connection(serv_addr : tuple[str, int]):
    tcp_serv_sock, tcp_serv_addr = create_TCPsocket(serv_addr)
    tcp_serv_sock.connect(serv_addr)
    
    return tcp_serv_sock, tcp_serv_addr