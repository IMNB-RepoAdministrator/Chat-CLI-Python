# Server

Specifications and features document for components of server.

## Broadcast

Server will attempt to broadcast itself to entire LAN if `allow-broadcast-found` set to `true`, else it will
just use default `<socket>-server-ip` and `<socket>-server-port` to wait client connect to it. Broadcast address config can be found in `shared/config/sharedconfig.yaml`. 

After found then client and server will use this address to initialize handshake and encryption if `allow-authentication`, `allow-encrytion-file` and `allow-encrytion-chat` set to `true` or else it will just connect client to server directly.

Default config:

- Broadcast address: `255.255.255.255`
- Broadcast port: `28010`

## Initialize connection

Server will try to connect to client instead (meaning client will listen for server). The client's udp port is the port that the client used for broadcasting and tcp port is +1 from udp port.

Example:

- Server found client on address `("127.0.0.1", 12346)` $\rightarrow$ Server will attempt to connect on port `12347` (tcp) and `12346` (udp)