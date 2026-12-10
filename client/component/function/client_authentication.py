import socket
import time

from ..single_instance.client_register import client_register
from shared.model.model_socket import socket_property
from shared.comm.key_recv import key_recv
from shared.comm.header_send import enc_key_header_send
from shared.file.get_config_path import get_config_path
from shared.extra.timeout import timeout

PACKET_SIZE = get_config_path("shared")["packet-size"]

@timeout(get_config_path("client")["auth-timeout"], False)
def client_authentication(sock_dict : dict[str, tuple[socket.socket, socket_property]], token : str, client_instance):
    pub = client_instance.key("public")
    priv = client_instance.key("private")
    
    sv_tcp_sock = sock_dict["sv-tcp"]
    
    recv = key_recv(sv_tcp_sock, PACKET_SIZE)
    enc_key_header_send(sv_tcp_sock, recv.encode(), pub, token)
    
    print("Sent public key with token to server.")
    
    print("Server public key:")
    print(recv, end="")
    
    print("Registering...")
    client_register().add_pub_server(recv)

    return True
    