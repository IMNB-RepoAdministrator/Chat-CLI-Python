import pathlib
import queue
import socket
import sys
import time

sys.path.append(str(pathlib.Path.cwd())) # Resolve import

from shared.comm.response import response
from shared.extra.run_only_thread import run_only_thread
from shared.extra.timeout import timeout
from shared.extra.timeout_receive import timeout_receive
from shared.file.get_config_path import get_config_path
from shared.sock import create_socket as sock_create

from ..single_instance.sv_limiter import sv_limiter
from ..single_instance.sv_logger import sv_logger

SERVER_ADDR = socket.gethostbyname(socket.gethostname())

class sv_broadcaster:
    """
    **Description**:
        Instantiate a **Broadcaster** object and automatically bind itself to `broadcast-server-port`.
        This object contains common method that will be use for the server.
        
    **NOTE**: This is only for handling connection, not the entire application itself.
    """
        
    def __init__(self):        
        shared_config = get_config_path("shared")
        
        self.broadcast_socket, self.broadcast_property = sock_create.create_UDPsocket(
            (
                shared_config["broadcast-addr"], 
                shared_config["broadcast-port"]
            )
        )
        
        self.broadcast_socket.bind((self.broadcast_property.addr, self.broadcast_property.port))
        
        self.limiter_instance = sv_limiter()
        self.return_queue = queue.Queue()
        self.thread_list = []
                
        self.SIZE = shared_config["packet-size"]
        self.WAIT_TIMEOUT = shared_config["wait-timeout-length"]        
        self.REPEATING_RATE = shared_config["repeating-rate"]
        self.DISCOVER_TIMEOUT = shared_config["discover-timeout"]
        
        sv_logger.logged("Initalized sever broadcaster.", "DEBG")


    ## Private methods
    def _refresh_socket(self):
        shared_config = get_config_path("shared")

        self.broadcast_socket, self.broadcast_property = sock_create.create_UDPsocket(
            (
                shared_config["broadcast-addr"], 
                shared_config["broadcast-port"]
            )
        )
        
        self.broadcast_socket.bind((self.broadcast_property.addr, self.broadcast_property.port))

    def _return_helper(self, q : queue.Queue, f, *a, **ka):
        if not callable(f):
            raise TypeError("Function is not callable.")

        q.put(f(*a, **ka))

    def _sv_synchronize(self, addr : socket._RetAddress):
        """
        **PRIVATE METHOD**
        
        Initializing handshake and synchronize with client. If not possible, return None.
        """
            
        @timeout(self.WAIT_TIMEOUT, sv_logger.logged("Disconnected due to timeout.", "ERRR")) # Because you can't pass self attribute from outside for some reason smh.
        def decorated_sync():
            nonlocal addr
            
            while True:
                rep_msg = b""
                
                self.broadcast_socket.sendto(response("SVRANS_REQUEST"), addr)
                packet = timeout_receive(self.SIZE, "UDP", self.broadcast_socket, self.REPEATING_RATE)
                
                # packet = self.broadcast_socket.recvfrom(self.SIZE)
                
                if packet != None:                   
                    rep_msg = packet[0]
                    rep_addr = packet[1]

                    if rep_addr != addr:
                        sv_logger.logged(f"Address mismatch {rep_addr} from {addr}.", "ERRR")

                    elif rep_msg == response("CLI_ACK"):
                        self.broadcast_socket.sendto(b"", addr)
                        sv_logger.logged(f"Established connection with address {addr}.", "DEBG")
                        return addr
                    
                # time.sleep(self.REPEATING_RATE)
                                            
        return decorated_sync()
            
    ## Public methods

    def broadcast_discover(self):
        """
        Discover client by broadcasting.
        """

        sv_logger.logged("Reinitialize/Initialize broadcast socket.", "DEBG")
        self._refresh_socket()

        @timeout(self.DISCOVER_TIMEOUT, sv_logger.logged("Broadcast discover timeout.", "WARN"))
        def decorator():
            packet = self.broadcast_socket.recvfrom(self.SIZE)

            message = packet[0]
            addr = packet[1]

            sv_logger.logged(f"Trying to establish connection with address {addr}.", "DEBG")

            if addr == (SERVER_ADDR, self.broadcast_property.port):
                sv_logger.logged("Attempts to connect to self on the same port.", "ERRR")
                return
                
            if message == response("ASK_REQUEST"):
                if not self.limiter_instance.retrievable(addr):
                    return
        
                else:
                    thread = run_only_thread(self._return_helper, self.return_queue, self._sv_synchronize, addr)
                    self.thread_list.append(thread)
                    self.thread_list[len(self.thread_list) - 1].start()
        
        return decorator()
 
    def broadcast_return(self):
        sv_logger.logged("Gathering return from broadcaster's helper functions.", "DEBG")

        for thread in self.thread_list:
            if thread.is_running():
                continue

            thread.join()
            self.thread_list.remove(thread)

        addr_queue = queue.Queue()
        
        while not self.return_queue.empty():
            addr = self.return_queue.get()
            
            if addr == None:
                continue
            
            addr_queue.put(addr)
        
        return addr_queue
    
    def stop_broadcaster(self):
        sv_logger.logged(f"Closing {len(self.thread_list)} broadcaster's thread.", "DEBG")
        
        if len(self.thread_list) != 0:
            for thread in self.thread_list:
                thread.join()

            self.broadcast_socket.close()
        
        sv_logger.logged("Stopped broadcaster.", "DEBG")