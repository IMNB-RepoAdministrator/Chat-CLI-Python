import pathlib
import sys
sys.path.append(str(pathlib.Path.cwd())) # Resolve import

from .server.server import server

if __name__ == "__main__":
    chat_server = server(True, True)
    
    try:
        chat_server.run()
    
    except KeyboardInterrupt as e:
        chat_server.stop()
        