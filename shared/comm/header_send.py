"""
    Send data with header (header template is in specs/).
"""

import socket
import base64

from shared.model.model_socket import socket_property
from shared.crypto.encrypt import Encrypt
from ._get_default_header_format import _get_default_header_format
from shared.sock.prohibited import UDP_NOT_SUPPORTED, TCP_NOT_SUPPORTED

@UDP_NOT_SUPPORTED
def enc_key_header_send(sock : tuple[socket.socket, socket_property], target_public_key : bytes, public_key : bytes, token : str):
    header = _get_default_header_format("key", public_key)
    encrypted = Encrypt(token, target_public_key)
    header_with_data = header + f"Encrypted-Token: {base64.b64encode(encrypted)}".encode() + "\r\n".encode() + public_key
    sock[0].sendall(header_with_data)
    return True


@UDP_NOT_SUPPORTED
def enc_send_msg_header_send(sock : tuple[socket.socket, socket_property], user_token : str, target_token : str, target_pubkey : bytes, msg : bytes):
    enc_msg = Encrypt(msg, target_pubkey)
    hdefault = _get_default_header_format("msg", enc_msg)
    header_with_data = hdefault + f"From: {user_token}\n".encode() + f"To: {target_token}".encode() + "\r\n".encode() + enc_msg
    
    sock[0].sendall(header_with_data)
    return True


@UDP_NOT_SUPPORTED
def enc_send_file_header_send(sock : tuple[socket.socket, socket_property], user_token : str, target_token : str, target_pubkey : bytes, file_name : str, file_data : bytes):
    enc_file = Encrypt(file_data, target_pubkey)
    hdefault = _get_default_header_format("msg", enc_file)
    header_with_data = hdefault + f"From: {user_token}\n".encode() + f"To: {target_token}\n".encode() + f"File-Name: {file_name}".encode() + "\r\n".encode() + enc_file
    
    sock[0].sendall(header_with_data)
    return True

@UDP_NOT_SUPPORTED
def enc_command_header_send(sock : tuple[socket.socket, socket_property], target_pubkey : bytes, command : bytes, msg : bytes):
    enc_msg = Encrypt(msg, target_pubkey)
    hdefault = _get_default_header_format("command", enc_msg)
    header_with_data = hdefault + f"Command: {command}\n".encode() + "\r\n".encode() + enc_msg
    sock[0].sendall(header_with_data)
    return True

@TCP_NOT_SUPPORTED
def enc_set_status_header_send(sock : tuple[socket.socket, socket_property], target_pubkey : bytes, msg : bytes):
    enc_msg = Encrypt(msg, target_pubkey)
    hdefault = _get_default_header_format("command", enc_msg)
    header_with_data = hdefault + f"Command: status\n".encode() + "\r\n".encode() + enc_msg
    sock[0].sendto(header_with_data, (sock[1].target_addr, sock[1].target_port))
    return True
