import pathlib
import sys
import socket
import random

sys.path.append(str(pathlib.Path.cwd()))  # Resolve import

from typing import Literal
from shared.sock.create_socket import create_TCPsocket, create_UDPsocket
from shared.crypto.create_pairs import create_pairs
from client.component.single_instance.client_broadcaster import client_broadcaster
from client.component.single_instance.client_register import client_register
from client.component.function.client_sv_routing import client_sv_routing

class client:
    """
    Instantiate a "Client" object which represents `client` part in server - client model.
    """
    pairs = None
    self_token = None
    
    @classmethod
    def key(cls, type : Literal["public", "private"]):
        if cls.pairs == None:
            cls.pairs = create_pairs()
        
        if type == "public":
            return cls.pairs[0]
            
        else:
            return cls.pairs[1]

    def __init__(self, token : str):
        print("Initializing client...")
        client_register()
        self.token = token
        
        self.port = random.randint(20000, 65536)
        self.addr = socket.gethostbyname(socket.gethostname())
        
        self.tcp_sock = create_TCPsocket((self.addr, self.port))
        self.tcp_sock[0].bind((self.addr, self.port + 1))
        self.tcp_sock[0].listen(4096)

        self.udp_sock = create_UDPsocket((self.addr, self.port))
        self.udp_sock[0].bind((self.addr, self.port))
        
        self.sock_dict = {
            "udp" : self.udp_sock,
            "tcp" : self.tcp_sock
        }

        self.broadcaster = client_broadcaster(self.udp_sock)
                
    def run(self):
        print("Finding server...")
        addr = self.broadcaster.broadcast_discover()

        if addr is not None:
            print(f"Broadcast connection establish from {addr}.")
            client_sv_routing(self.sock_dict, self.token, self)
            
            print(f"Exiting client...")

        else:
            print("Server discovery timed out. Exiting client...")

