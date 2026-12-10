import pathlib
import queue
import sys
import threading
import random
from typing import Literal

sys.path.append(str(pathlib.Path().absolute()) + "/server")

from component.instances.sv_broadcaster import sv_broadcaster
from component.single_instance.sv_limiter import sv_limiter
from component.single_instance.sv_logger import sv_logger
from component.single_instance.sv_registry import sv_registry
from component.function.sv_client_routing import sv_client_routing
from config.get_exception import get_exception

from shared.extra.placeholder import placeholer
from shared.extra.run_only_thread import run_only_thread
from shared.extra.random_token import random_token
from shared.extra.infinite_execute_thread import infinite_execute_thread
from shared.file.get_config_path import get_config_path
from shared.crypto.create_pairs import create_pairs

from .get_host import get_host

class server:    
    """
    Instantiate a "Server" object which represent `server` part in server - client model.
    """
    
    # Class region
    pairs = None
    self_token = None
    
    @classmethod
    def key(cls, type : Literal["public", "private"]):
        if cls.pairs == None:
            cls.pairs = create_pairs()
        
        if type == "public":
            return cls.pairs[0]
            
        else:
            return cls.pairs[1]

    @classmethod
    def token(cls):
        if cls.self_token == None:
            cls.self_token = random_token()
        
        return cls.self_token
        
    # Instance region
    def __init__(self, quiet : bool, write_log : bool):                
        self.__is_stopped = threading.Event()
        self.__write_log = write_log
        self.__gc_thread = None
        self.__bc_collector_thread = None
        self.__bc_discover_thread = None
        self.__helper_return = queue.Queue()
        
        self.broadcaster = sv_broadcaster()
        self.return_queue = queue.Queue()
        self.database = sv_registry()
        self.limiter = sv_limiter()
        self.logger = sv_logger(quiet)
        self.lock = threading.Lock()
        
        for exception in get_exception():
            self.limiter.add_exception(exception)

        self.server_thread = None
        self.client_threads = []
        self.join_timeout = get_config_path("server")["thread-join-timeout"]
        self.gc_sleep = get_config_path("server")["gc-sleep-interval"]
        self.repeating_rate = get_config_path("shared")["repeating-rate"]
        
    ## Private methods
    def _queue_resoultion(self):

        while not self.return_queue.empty():
            addr = self.return_queue.get()
            
            if addr == None:
                continue
            
            else:
                with self.lock:
                    new_client_thread = run_only_thread(sv_client_routing, addr, self)
                    self.client_threads.append(new_client_thread)
                    self.client_threads[len(self.client_threads) - 1].start()

    def _run(self):
        while not self.__is_stopped.is_set():
            self.return_queue = self.__helper_return.get()
            self._queue_resoultion()
            
    def _return_helper(self, q : queue.Queue, f, *a, **ka):
        if not callable(f):
            raise TypeError("Function is not callable.")

        q.put(f(*a, **ka))

    def _garbage_thread_clean(self):
        with self.lock:
            for thread_index in range(len(self.client_threads)):
                thread = self.client_threads[thread_index]
                thread.join(self.join_timeout)
                
                if not thread.is_running():
                    self.client_threads[thread_index] = None
        
            index = 0
            while index < len(self.client_threads):
                if self.client_threads[index] == None:
                    self.client_threads.pop(index)

                else:
                    index += 1

    ## Public methods
    
    def stop(self):
        print("\nStopping server...")
        
        self.__is_stopped.set()

        if self.server_thread == None:
            self.logger.logged("Server is not running yet.", "ERRR")

        else:
            self.server_thread.terminate()
            self.logger.logged("Terminated server's thread.", "DEBG")
            
        if self.__gc_thread == None:
            self.logger.logged("Garbage collector is not running yet.", "ERRR")

        else:
            self.__gc_thread.terminate()
            self.logger.logged("Terminated garbage collector's thread.", "DEBG")

        if self.__bc_collector_thread == None:
            self.logger.logged("Broadcast return is not running yet.", "ERRR")

        else:
            self.__bc_collector_thread.terminate()
            self.logger.logged("Terminated broadcast return's thread.", "DEBG")

        if self.__bc_discover_thread == None:
            self.logger.logged("Broadcast discover is not running yet.", "ERRR")

        else:
            self.__bc_discover_thread.terminate()
            self.logger.logged("Terminated broadcast discover's thread.", "DEBG")

        self.broadcaster.stop_broadcaster()
        self.database.stop_registry()
            
        if self.__write_log:
            self.logger.write()

    def run(self):
        print("Starting server at", get_host())
        self.server_thread = run_only_thread(self._run)
        self.__gc_thread = infinite_execute_thread(self.gc_sleep, self._garbage_thread_clean)
        self.__bc_collector_thread = infinite_execute_thread(self.repeating_rate, self._return_helper, self.__helper_return, self.broadcaster.broadcast_return)
        self.__bc_discover_thread = infinite_execute_thread(self.repeating_rate, self.broadcaster.broadcast_discover)

        self.server_thread.start()
        self.__gc_thread.start()
        self.__bc_discover_thread.start()
        self.__bc_collector_thread.start()

        self.server_thread.join()
        self.__gc_thread.join()
        
            
            