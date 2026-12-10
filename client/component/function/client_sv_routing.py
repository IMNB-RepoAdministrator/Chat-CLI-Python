import socket
from shared.model.model_socket import socket_property
from .client_connection_init import client_connection_init
from .client_authentication import client_authentication
from client.app.app import app

def client_sv_routing(sock_dict : dict[str, tuple[socket.socket, socket_property]], token : str, client_instance):
    tcp_sock = sock_dict["tcp"]
    udp_sock = sock_dict["udp"]
    
    socket_dict = client_connection_init(sock_dict)
    
    if socket_dict == None:
        return

    if not client_authentication(socket_dict, token, client_instance):
        print("Authentication failed.")
        
    else:
        print("Authentication completed.")
        print("Running app...")
        new_app_instance = app(client_instance, token, sock_dict)
        new_app_instance.run()

    # if not token:
    #     sv_logger.logged(f"Authentication with client at address {client_addr} failed.", "ERRR")
    #     sv_send_not_valid(socket_dict)
    #     socket_dict["tcp"][0].close() #type: ignore
    #     socket_dict["udp"][0].close() #type: ignore
    #     return
    
    # else:
    #     sv_logger.logged(f"Authentication with client at address {client_addr} successfully.", "INFO")
    #     new_app_object = app(token)
    #     new_app_object.run()