import socket
from shared.model.model_socket import socket_property
from shared.extra.timeout import timeout
from shared.file.get_config_path import get_config_path


@timeout(get_config_path("server")["init-timeout"])
def client_connection_init(sock_dict : dict[str, tuple[socket.socket, socket_property]]):
    tcp_sock = sock_dict["tcp"]
    udp_sock = sock_dict["udp"]

    sv_sock, sv_addr = tcp_sock[0].accept()
    new_udp_sock_prop = socket_property("UDP", udp_sock[1].addr, udp_sock[1].port, sv_addr[0], sv_addr[1] - 1)
    
    sock_dict["udp"] = (udp_sock[0], new_udp_sock_prop)
    sock_dict["sv-tcp"] = (sv_sock, socket_property("TCP", sv_addr[0], sv_addr[1]))
    return sock_dict