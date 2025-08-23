import socket
import threading

# --- Client Setup ---
nickname = input("Choose a nickname: ")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 12345))

def receive():
    """Listens for messages from the server."""
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("An error occurred! Disconnected from server.")
            client.close()
            break

def write():
    """Takes user input and sends it to the server."""
    while True:
        try:
            message = f'{nickname}: {input("")}'
            client.send(message.encode('utf-8'))
        except:
            break

# --- Start Threads for Receiving and Writing ---
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()