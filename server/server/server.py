import pathlib
import queue
import sys
import threading

sys.path.append(str(pathlib.Path().absolute()) + "/server")

from component.sv_broadcaster import sv_broadcaster
from component.sv_limiter import sv_limiter
from component.sv_logger import sv_logger
from component.sv_registry import sv_registry
from config.get_exception import get_exception

from shared.extra.placeholder import placeholer
from shared.extra.run_only_thread import run_only_thread

from .get_host import get_host


class server:    
    """
    Instantiate a "Server" object which represent `server` part in server - client model.
    """
    
    def __init__(self, quiet : bool, write_log : bool):
        self.__is_stopped = threading.Event()
        self.__write_log = write_log
        
        self.broadcaster = sv_broadcaster()
        self.return_queue = queue.Queue()

        self.database = sv_registry()
        self.limiter = sv_limiter()
        self.logger = sv_logger(quiet)
        
        for exception in get_exception():
            self.limiter.add_exception(exception)

        self.server_thread = None

    ## Private methods
    def _queue_resoultion(self, q):
        while not self.return_queue.empty():
            addr = self.return_queue.get()
            
            if addr == None:
                continue
            
            else:
                placeholer("client_route", addr)
    
    def _run(self):
        while not self.__is_stopped.is_set():
            self.broadcaster.broadcast_discover()
            
            self.return_queue = self.broadcaster.broadcast_return()
            
            self._queue_resoultion(self._return_helper)

    def _return_helper(self, q : queue.Queue, f, *a, **ka):
        if not callable(f):
            raise TypeError("Function is not callable.")

        q.put(f(*a, **ka))

    ## Public methods
    
    def stop(self):
        if self.server_thread == None:
            raise SystemError("Server is not run yet.")

        print("\nStopping server...")
        self.__is_stopped.set()
        self.server_thread.terminate()
        self.broadcaster.stop_broadcaster()
        self.database.stop_registry()

        if self.__write_log:
            self.logger.write()

    def run(self):
        print("Starting server at", get_host())
        self.server_thread = run_only_thread(self._run)
        self.server_thread.start()
        self.server_thread.join()
            
            
            