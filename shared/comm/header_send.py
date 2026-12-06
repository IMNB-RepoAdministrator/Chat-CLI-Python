"""
    Send data with header (header template is in specs/).
"""

import socket
import textwrap
import base64

from typing import Literal

from shared.model.model_socket import socket_property
from shared.crypto.encrypt import Encrypt
from ._get_default_header_format import _get_default_header_format

def enc_key_header_send(sock : tuple[socket.socket, socket_property], target_public_key : bytes, public_key : bytes, token : str):
    if sock[1].type == "UDP":
        raise ValueError("UDP is not supported for this operation.")

    header = _get_default_header_format("key", public_key)
    encrypted = Encrypt(token, target_public_key)
    header_with_data = header + f"Encrypted-Token: {base64.b64encode(encrypted)}".encode() + "\r\n".encode() + public_key

    sock[0].sendall(header_with_data)
    return True
    
def enc_send_header_send(sock : tuple, type : Literal["file", "message"], token : str, target_pubkey : bytes):
    ...
    
def general_header_send(sock : tuple[socket.socket, socket_property], type : Literal["request", "response"], data : bytes, addr : tuple[str, int] | None = None):
    header = _get_default_header_format(type, data)
    header_with_data = header + "\r\n".encode() + data
    
    if sock[1].type == "UDP":
        if addr == None:
            raise ValueError("Address is needed for UDP.")
        
        sock[0].sendto(header_with_data, addr)
    
    else:
        sock[0].send(header_with_data)