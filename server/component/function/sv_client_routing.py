from .sv_authentication import sv_authentication
from .sv_init_connection import sv_init_connection
from component.single_instance.sv_logger import sv_logger
from app.app import app

def sv_client_routing(client_addr, server):
    socket_dict = sv_init_connection(client_addr)
    
    if socket_dict == None:
        return

    token = sv_authentication(socket_dict, server)
    if not token:
        sv_logger.logged(f"Authentication with client at address {client_addr} failed.", "ERRR")
        return
    
    else:
        sv_logger.logged(f"Authentication with client at address {client_addr} successfully.", "INFO")
        new_app_object = app(token)
        new_app_object.run()