import socket
from shared.extra.timeout import timeout
from shared.file.get_config_path import get_config_path
from shared.sock.create_socket import create_TCPsocket, create_UDPsocket
from component.single_instance.sv_logger import sv_logger
from server.server.server_random_addr_port import sv_random_addr_port

SERVER_CONFIG = get_config_path("server")    

@timeout(SERVER_CONFIG["init-timeout"], sv_logger.logged(f"Initialize connection with client failed.", "ERRR"))
def sv_init_connection(client_addr : tuple[str, int]):
    def _tcp_try_connect(tcp_sock, addr):
        try:
            tcp_sock.connect(addr)
            return True
        
        except ConnectionRefusedError:
            return False

    udp_server_addr_port = sv_random_addr_port("udp")
    tcp_server_addr_port = (udp_server_addr_port[0], udp_server_addr_port[1] + 1)
    
    tcp_client_addr = (client_addr[0], client_addr[1] + 1)
    socket_dict = {
        "tcp" : None,
        "udp" : None,
    }

    socket_dict["udp"] = create_UDPsocket(udp_server_addr_port, client_addr) # type: ignore
    socket_dict["udp"][0].bind((socket_dict["udp"][1].addr, socket_dict["udp"][1].port))
    
    socket_dict["tcp"] = create_TCPsocket(tcp_server_addr_port) #type: ignore
    socket_dict["tcp"][0].bind((socket_dict["tcp"][1].addr, socket_dict["tcp"][1].port))
    
    while not _tcp_try_connect(socket_dict["tcp"][0], tcp_client_addr):
        continue
            
    return socket_dict
    