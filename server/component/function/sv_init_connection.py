import socket
from shared.extra.timeout import timeout
from shared.file.get_config_path import get_config_path
from shared.sock.create_socket import create_TCPsocket, create_UDPsocket
from component.single_instance.sv_logger import sv_logger

SERVER_CONFIG = get_config_path("server")    

def sv_init_connection(client_addr):
    
    @timeout(SERVER_CONFIG["init-timeout"], sv_logger.logged(f"Initialize connection with client at address {client_addr} failed.", "ERRR"))
    def decorator_sv_init_connection():
        def _tcp_try_connect(addr):
            try:
                tcp_created = create_TCPsocket(addr)
                tcp_created[0].connect(addr)
                return tcp_created
            
            except ConnectionRefusedError:
                return None
            
        socket_dict = {
            "tcp" : None,
            "udp" : None
        }
        
        tcp_sock = None

        tcp_client_addr = (client_addr[0], client_addr[1] + 1)
        
        while tcp_sock == None:
            tcp_sock = _tcp_try_connect(tcp_client_addr)
            
        socket_dict["udp"] = create_UDPsocket(client_addr) # type: ignore
        socket_dict["tcp"] = tcp_sock # type: ignore
    
        return socket_dict
    
    return decorator_sv_init_connection()