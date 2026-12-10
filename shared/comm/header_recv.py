import socket
import yaml
import base64
from shared.model.model_socket import socket_property
from shared.crypto.decrypt import Decrypt
from shared.file.get_config_path import get_config_path
from shared.sock.prohibited import UDP_NOT_SUPPORTED, TCP_NOT_SUPPORTED
from shared.extra.timeout import timeout

PACKET_SIZE = get_config_path("shared")["packet-size"]

def _tcp_recvall_helper(sock : socket.socket, current_data : bytes, total_data_size : int):
    if total_data_size - len(current_data) <= 0:
        return current_data

    else:
        return _tcp_recvall_helper(sock, current_data + sock.recv(PACKET_SIZE), total_data_size)

def _udp_recvall_helper(sock : socket.socket, current_data : bytes, total_data_size : int):
    if total_data_size - len(current_data) <= 0:
        return current_data

    else:
        return _udp_recvall_helper(sock, current_data + sock.recvfrom(PACKET_SIZE)[1], total_data_size)

@UDP_NOT_SUPPORTED
def enc_key_header_recv(sock : tuple[socket.socket, socket_property], private_key : bytes, packet_size : int):
    client_recv = sock[0].recv(packet_size).decode().split('\r\n')
    yaml_load = yaml.safe_load(client_recv[0])
    
    if yaml_load["Type"] != "key":
        raise ValueError("Packet doesn't support this feature.")
    
    if yaml_load.get("Encrypted-Token") == None:
        raise ValueError("Packet doesn't have encrypred token.")

    encrypted_token = base64.b64decode(yaml_load["Encrypted-Token"][2:-1].encode())
    client_token = Decrypt(encrypted_token, private_key, True)
    
    return (client_token, client_recv[1])

@UDP_NOT_SUPPORTED
def tcp_recvall_data(sock : tuple[socket.socket, socket_property], timeout_length : int):
    """
    Receive all data from client using tcp. Return as: Header Field - Header Type - Data
    """
    
    @timeout(timeout_length)
    def wrapper():
        try:
            data = sock[0].recv(PACKET_SIZE)
            while data == b"":
                data = sock[0].recv(PACKET_SIZE)

            splitted = data.split(b"\r\n")
            
            header_dict = yaml.safe_load(splitted[0].decode())
            total_data_size = header_dict["Size"]
            
            full_data = _tcp_recvall_helper(sock[0], data, total_data_size)
            
            return header_dict, header_dict["Type"], splitted[1]
        
        except TypeError as e:
            print("Something went wrong while receiving data. Could this be the client has quitted unexpectedly?", e)
            
    return wrapper()

@TCP_NOT_SUPPORTED
def udp_recvall_data(sock : tuple[socket.socket, socket_property], timeout_length : int):
    """
    Receive all data from client using tcp. Return as: Header Field - Header Type - Data
    """
    
    @timeout(timeout_length)
    def wrapper():
        try:
            data, addr = sock[0].recvfrom(PACKET_SIZE)
            while data == b"":
                data, addr = sock[0].recvfrom(PACKET_SIZE)
                
            splitted = data.split(b"\r\n")
            
            header_dict = yaml.safe_load(splitted[0].decode())
            total_data_size = header_dict["Size"]
            
            full_data = _udp_recvall_helper(sock[0], data, total_data_size)
            
            return header_dict, header_dict["Type"], splitted[1]
        
        except TypeError as e:
            print("Something went wrong while receiving data. Could this be the client has quitted unexpectedly?", e)

    return wrapper()
