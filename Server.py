import socket
import threading

# --- Connection Data ---
host = '127.0.0.1'
port = 12345

# --- Lists for Clients and their Nicknames ---
clients = []
nicknames = []

# --- Server Setup ---
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((host, port))
server.listen()
print(f"[*] Server is listening on {host}:{port}")


# --- Functions ---
def broadcast(message, sender_client=None):
    """Sends a message to all connected clients, optionally excluding the sender."""
    for client in clients:
        if client != sender_client:
            try:
                client.send(message)
            except:
                # Handle broken connections if a client disconnects abruptly
                client.close()
                if client in clients:
                    clients.remove(client)


def handle_client(client):
    """Handles an individual client's connection."""
    while True:
        try:
            # Receive message from a client
            message = client.recv(1024)
            if message:
                # --- THIS IS THE NEW LINE ---
                # Print the message to the server's console before broadcasting
                print(message.decode('utf-8'))

                broadcast(message, client)
            else:
                # Handle graceful disconnection
                raise ConnectionError()
        except:
            # If a client disconnects, find them, remove them, and announce their departure
            if client in clients:
                index = clients.index(client)
                clients.remove(client)
                client.close()
                nickname = nicknames[index]
                nicknames.remove(nickname)
                broadcast(f'{nickname} left the chat!'.encode('utf-8'))
                break


def receive():
    """Accepts new connections and starts a thread for each."""
    while True:
        client, address = server.accept()
        print(f"[*] Connected with {str(address)}")

        # Request and store the client's nickname
        client.send('NICK'.encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        # Announce the new client to everyone
        print(f"Nickname of the client is {nickname}")
        broadcast(f"{nickname} joined the chat!".encode('utf-8'))
        client.send("Connected to the server!".encode('utf-8'))

        # Start a new thread to handle this client's messages
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()


# --- Start the Server ---
receive()
