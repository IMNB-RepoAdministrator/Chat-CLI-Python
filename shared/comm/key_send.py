import socket
from ._get_default_header_format import _get_default_header_format
from shared.model.model_socket import socket_property

def key_send(sock : tuple[socket.socket, socket_property], public_key : bytes):
    if sock[1].type == "UDP":
        raise ValueError("Wrong type of connection. (UDP instead of TCP)")

    header = _get_default_header_format("key", public_key)
    header_with_data = header + "\r\n".encode() + public_key    
    sock[0].send(header_with_data)
    return True