import socket
from shared.model.model_socket import socket_property

def UDP_NOT_SUPPORTED(func):
    def decorator(*a, **ka):
        # if sock[1].type == "UDP":
        #     raise ValueError("UDP is not supported for this operation.")
        
        sock = None
        
        for param in a:
            if type(param) == tuple:
                if type(param[0]) == socket.socket and type(param[1]) == socket_property:
                    sock = param[1]

        if sock is not None and sock.type == "UDP":
            raise ValueError("UDP is not supported for this operation.")
        
        return func(*a, **ka)
        
    return decorator

def TCP_NOT_SUPPORTED(func):
    def decorator(*a, **ka):
        sock = None
        
        for param in a:
            if type(param) == tuple:
                if type(param[0]) == socket.socket and type(param[1]) == socket_property:
                    sock = param[1]

        if sock is not None and sock.type == "TCP":
            raise ValueError("TCP is not supported for this operation.")
        
        return func(*a, **ka)
        
    return decorator
