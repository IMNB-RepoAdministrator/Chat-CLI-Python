from typing import Literal

from ..file import get_config_path


def response(
    response : Literal[
        "ASK_REQUEST", 
        "SVRANS_REQUEST", 
        "CLI_ACK", 
        "INVALID_REQUEST", 
        "TIMED_OUT", 
        "DISCONNECTED"
        ]
    ):

    SHARED_CONFIG_FILE = get_config_path.get_config_path("shared")   

    response_list = {
        "ASK_REQUEST" : f"Who is Chat-CLI server? {SHARED_CONFIG_FILE['version']}",
        "SVRANS_REQUEST" : f"I am Chat-CLI server. {SHARED_CONFIG_FILE['version']}",
        "CLI_ACK" : f"Chat-CLI Client Acknowledge. {SHARED_CONFIG_FILE['version']}",
        "INVALID_REQUEST" : "Invalid request.",
        "TIMED_OUT" : "Timed out. Try again later.",
        "DISCONNECTED" : "Disconnected."
    }
    
    return response_list[response].encode()
