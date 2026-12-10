from .welcome import welcome
from shared.comm.header_send import enc_command_header_send
from client.component.single_instance.client_register import client_register

class app:
    def __init__(self, client_instance, token, sock_dict):
        self.client_instance = client_instance
        self.token = token
        self.sock_dict = sock_dict
        
    def run(self):
        welcome()
        enc_command_header_send(self.sock_dict["sv-tcp"], client_register().get_pub_server().encode(), b"list", b"--all")
        