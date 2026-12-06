import socket
import yaml
import base64
from shared.model.model_socket import socket_property
from shared.crypto.decrypt import Decrypt

def enc_key_header_recv(sock : tuple[socket.socket, socket_property], private_key : bytes, packet_size : int):
    if sock[1].type == "UDP":
        raise ValueError("UDP is not allowed for this operation.")

    client_recv = sock[0].recv(packet_size).decode().split('\r\n')
    yaml_load = yaml.safe_load(client_recv[0])
    
    if yaml_load["Type"] != "key":
        raise ValueError("Packet doesn't support this feature.")
    
    if yaml_load.get("Encrypted-Token") == None:
        raise ValueError("Packet doesn't have encrypred token.")

    encrypted_token = base64.b64decode(yaml_load["Encrypted-Token"][2:-1].encode())
    client_token = Decrypt(encrypted_token, private_key, True)
    
    return (client_token, client_recv[1])
