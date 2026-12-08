import pathlib
import sys

sys.path.append(str(pathlib.Path.cwd())) # Resolve import

from .server.server import server

if __name__ == "__main__":
    chat_server = server(False, True)
    
    try:
        chat_server.run()
    
    except KeyboardInterrupt:
        chat_server.stop()
        