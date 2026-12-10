from shared.comm.header_recv import tcp_recvall_data, udp_recvall_data
from shared.crypto.decrypt import Decrypt
from shared.file.get_config_path import get_config_path
from component.single_instance.sv_logger import sv_logger

import time
class app:
    def __init__(self, socket_dict, token, server_instance):
        self.client_token = token
        self.socket_dict = socket_dict
        self.server_instance = server_instance
        self.config = get_config_path("server")
        
    def run(self):
        while True:
            try:
                recv = tcp_recvall_data(self.socket_dict["tcp"], self.config["tcp-recv-timeout"])
                recv_udp = udp_recvall_data(self.socket_dict["udp"], self.config["udp-recv-timeout"])
            
                print(Decrypt(recv[2], self.server_instance.key("private"), True)) #type: ignore
                print(recv)
                print(recv_udp)
            
            except BrokenPipeError, TypeError:
                sv_logger.logged(f"User quitted unexpectedly.", "ERRR")
                return

            # except Exception as e:
            #     sv_logger.logged(f"There was something wrong while processing received data. Error: {e}", "ERRR")
            #     return