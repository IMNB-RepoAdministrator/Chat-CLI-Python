import socket

CURRENT_HOST = socket.gethostbyname(socket.gethostname())

def get_host():
    return socket.gethostbyname(socket.gethostname())