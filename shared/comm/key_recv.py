import socket
import yaml
import base64
from shared.model.model_socket import socket_property

def key_recv(sock : tuple[socket.socket, socket_property], packet_size : int):
    if sock[1].type == "UDP":
        raise ValueError("UDP is not allowed for this operation.")

    client_recv = sock[0].recv(packet_size).decode().split('\r\n')
    yaml_load = yaml.safe_load(client_recv[0])
    
    if yaml_load["Type"] != "key":
        raise ValueError("Packet doesn't support this feature.")
    
    if yaml_load.get("Encrypted-Token") != None:
        raise ValueError("Packet have encrypred token.")

    return client_recv[1]
    
