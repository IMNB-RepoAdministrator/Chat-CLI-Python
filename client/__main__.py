import pathlib
import sys

sys.path.append(str(pathlib.Path.cwd()))  # Resolve import

from shared.extra.run_only_thread import run_only_thread

from .client.client import client
from .app.input_username import input_username

if __name__ == "__main__":    
    username = input_username()
    chat_client = client(username)
    client_thread = run_only_thread(chat_client.run)

    try:
        client_thread.start()
        client_thread.join()
        
    except KeyboardInterrupt:
        client_thread.terminate()
        print("Client terminated.")