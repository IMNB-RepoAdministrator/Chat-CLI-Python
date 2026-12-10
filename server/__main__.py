import pathlib
import sys

sys.path.append(str(pathlib.Path.cwd())) # Resolve import

from .server.server import server
from shared.file.get_config_path import get_config_path


if __name__ == "__main__":
    quiet = get_config_path("server")["allow-server-debug-msg"]
    logging = get_config_path("server")["allow-server-logging"]
    
    chat_server = server(not quiet, logging)
    
    try:
        chat_server.run()
    
    except KeyboardInterrupt:
        chat_server.stop()
        