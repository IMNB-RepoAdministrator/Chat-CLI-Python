from .sv_authentication import sv_authentication
from .sv_init_connection import sv_init_connection
from .sv_send_not_valid import sv_send_not_valid
from component.single_instance.sv_logger import sv_logger
from app.app import app

def sv_client_routing(client_addr : tuple[str, int], server):
    socket_dict = sv_init_connection(client_addr)
    
    if socket_dict == None:
        return

    token = sv_authentication(socket_dict, server)

    if not token:
        sv_logger.logged(f"Authentication with client at address {client_addr} failed.", "ERRR")
        sv_send_not_valid(socket_dict)
        socket_dict["tcp"][0].close() #type: ignore
        socket_dict["udp"][0].close() #type: ignore
        return
    
    else:
        sv_logger.logged(f"Authentication with client at address {client_addr} successfully.", "INFO")
        new_app_object = app(socket_dict, token, server)
        new_app_object.run()