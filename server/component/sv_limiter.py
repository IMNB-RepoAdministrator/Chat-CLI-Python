import time

from shared.file.get_config_path import get_config_path

from .sv_logger import sv_logger

SERVER_CONFIG = get_config_path("server")

class sv_limiter:
    __instance = None
    
    def __new__(cls):
        """
        Get `sv_limiter` singleton instance.
        
        `sv_limiter` act as request/connect limiter for server to prevent some simple DDOS attack from client.
        """
        
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
            cls._addr_list = {}
            cls._exception_list = {}
 
        return cls.__instance
    
    @classmethod
    def retrievable(cls, addr):
        if cls._exception_list.get(addr) != None:
            return True
        
        current_time = time.time()
        
        if cls._addr_list.get(addr) == None:
            cls._addr_list[addr] = {
                "times" : 1,
                "cd" : current_time + SERVER_CONFIG["reconnecting-refresh"],
            }
                    
        else:
            if cls._addr_list[addr]["times"] == SERVER_CONFIG["limit-reconnecting"] and time.time() < cls._addr_list[addr]["cd"]:
                sv_logger.logged(f"{addr} attempts reconnected too many times.", "WARN")
                return False
            
            elif current_time >= cls._addr_list[addr]["cd"]:
                sv_logger.logged(f"Refreshing attempts for address {addr}.", "DEBG")
                cls._addr_list[addr] = {
                    "times" : 1,
                    "cd" : current_time + SERVER_CONFIG["reconnecting-refresh"],
                }

            else:
                cls._addr_list[addr]["times"] += 1

        return True
    
    @classmethod
    def address_list(cls):
        return cls._addr_list
    
    @classmethod
    def add_exception(cls, addr):
        cls._exception_list[addr] = 1
        
    @classmethod
    def exception_list(cls):
        return cls._exception_list