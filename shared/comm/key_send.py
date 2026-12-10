import socket
from ._get_default_header_format import _get_default_header_format
from shared.model.model_socket import socket_property
from shared.sock.prohibited import UDP_NOT_SUPPORTED

@UDP_NOT_SUPPORTED
def key_send(sock : tuple[socket.socket, socket_property], public_key : bytes):
    header = _get_default_header_format("key", public_key)
    header_with_data = header + "\r\n".encode() + public_key    
    sock[0].sendall(header_with_data)
    return True