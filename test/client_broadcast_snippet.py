import socket
import time
import random
import yaml

from shared.comm.response import response
from shared.extra.timeout_receive import timeout_receive
from shared.comm.header_send import enc_key_header_send
from shared.extra.random_token import random_token
from shared.crypto.create_pairs import create_pairs
from shared.sock.create_socket import create_TCPsocket

pub, prv = create_pairs()

# Client address
CLIENT_HOST = socket.gethostbyname(socket.gethostname())
CLIENT_PORT = random.randint(20000, 65535)

print("Client address:", CLIENT_HOST)
# Create UDP socket and save broadcast address and port.
HOST = "255.255.255.255"
PORT = 28010

new_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
tcp_new = create_TCPsocket((CLIENT_HOST, CLIENT_PORT + 1))
tcp_new_sock = tcp_new[0]
new_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
new_sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

new_sock.bind((CLIENT_HOST, CLIENT_PORT))
tcp_new_sock.bind((CLIENT_HOST, CLIENT_PORT + 1))

print("Listening...")
tcp_new_sock.listen(4096)

addr = None
attempt_count = 0

try:
    while True:
        new_sock.sendto(b"Who is Chat-CLI server? 1.0.0", (HOST, PORT))  # Send request
        packet = timeout_receive(4096, "UDP", new_sock, 4)
        print("sent")
        # This in actual `client_broadcast should have timeout duration instead of waiting indefinitely

        # This is just to emulate inconsistant connection.
        # r = random.randrange(0, 10) / 10
        # print(r)        
        print(packet)

        if attempt_count == 10:
            time.sleep(random.randrange(5, 10) / 10)
            continue

        if packet == None:
            attempt_count += 1
            continue
        
        # else:
        #     new_sock.sendto(response("CLI_ACK"), (HOST, PORT))
        
        # Get address from packet got from server
        addr = packet[1]

        # Check if packet data content is valid with the protocol.
        if packet[0] == b"":
            break
        
        if packet[0] == b'I am Chat-CLI server. 1.0.0': # 1.0.0 should be replace with `version` in sharedconfig.yaml
            new_sock.sendto(b"Chat-CLI Client Acknowledge. 1.0.0", (HOST, PORT)) # same like above
        
except KeyboardInterrupt:
    pass


print("Broadcast connection establish from", addr)

print("Accepting...")
sock = tcp_new_sock.accept()

print("TCP Connection established with server: ", sock[0].getpeername())
msg = sock[0].recv(4096).decode().split("\r\n")
print(msg)

header_yaml = yaml.safe_load(msg[0])

if header_yaml["Type"] == "key":
    enc_key_header_send((sock[0], tcp_new[1]), msg[1].encode(), pub, random_token()) # Random token is temporarily being username.

tcp_new_sock.close()
new_sock.close()