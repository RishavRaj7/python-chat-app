# Python Multi-Threaded Chat Application

A real-time, command-line chat application built with Python's native `socket` and `threading` libraries. This project demonstrates core networking concepts, including client-server architecture, TCP sockets, and concurrent connection handling.

## Features

  * **Multi-User Chat Room:** Allows multiple clients to connect to a central server and communicate in real-time.
  * **Nickname Support:** Each client chooses a unique nickname upon connecting.
  * **Real-Time Broadcasting:** Messages sent by one client are instantly broadcast to all other connected clients.
  * **Connection Handling:** The server gracefully handles new client connections and disconnections, announcing them to the chat room.

## How to Run

This application requires two or more terminal windows.

1.  **Start the Server:**

    ```bash
    python server.py
    ```

    The server will start and begin listening for connections.

2.  **Start a Client:**

      * Open a new terminal.
      * Run the client script:
        ```bash
        python client.py
        ```
      * You will be prompted to enter a nickname.

3.  **Start More Clients:**

      * Repeat Step 2 in as many new terminals as you like to have multiple users in the chat.

## Technologies Used

  * **Language:** Python 3
  * **Core Libraries:**
      * `socket` for TCP network communication.
      * `threading` for concurrent handling of multiple clients.

<!-- end list --># python-chat-app