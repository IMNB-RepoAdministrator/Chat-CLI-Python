import random

from typing import Literal
from .get_host import get_host


def sv_random_addr_port(type : Literal["udp", "tcp"]):
    random_port = random.randint(20000, 65535)
    
    if type == "udp":
        return (get_host(), random_port)
    
    else:
        return (get_host(), random_port + 1)
