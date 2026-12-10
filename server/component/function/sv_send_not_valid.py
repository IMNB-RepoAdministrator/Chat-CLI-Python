import socket
import random
import yaml
import base64

from shared.file.get_config_path import get_config_path

PACKET_SIZE = get_config_path("shared")["packet-size"]

def sv_send_not_valid(client_socket_dict):
    udp_sock = client_socket_dict["udp"]
    udp_sock[0].sendto(b"Error: Authentication failed.", (udp_sock[1].target_addr, udp_sock[1].target_port))
    