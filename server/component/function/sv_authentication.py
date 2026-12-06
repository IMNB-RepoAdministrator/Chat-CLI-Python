import socket
import random
import yaml
import base64

from shared.file.get_config_path import get_config_path
from shared.comm.key_send import key_send
from shared.comm.header_recv import enc_key_header_recv
from shared.crypto.decrypt import Decrypt
from shared.extra.timeout import timeout
from server.component.single_instance.sv_registry import sv_registry

PACKET_SIZE = get_config_path("shared")["packet-size"]
AUTH_TIMEOUT = get_config_path("server")["auth-timeout"]

@timeout(AUTH_TIMEOUT, False)
def sv_authentication(client_socket_dict, server):
    def dec_sv_authentication():
        pub = server.key("public")
        priv = server.key("private")
        tcp_sock = client_socket_dict["tcp"]
        
        key_send(tcp_sock, pub)
        recv = enc_key_header_recv(tcp_sock, priv, PACKET_SIZE)
        
        sv_registry().registrer_token(recv[0], recv[1], tcp_sock)
        sv_registry().add_client(recv[0], f"{recv[0]}")
        sv_registry().write_entry(recv[0], online_status="False")

        print(sv_registry.token_details(recv[0]))
        return True
    
    return dec_sv_authentication()
