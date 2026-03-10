import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5002

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

def server_log_event(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("server.log", "a", encoding="utf-8") as file:
        file.write(f"{time} - {message}\n")
print("Server started")
server_log_event("SERVER STARTED")
clients = []
usernames = []

def get_time():
    return datetime.now().strftime("%H:%M:%S")

def show_msg_to_all(message, sender):
    for client in clients:
        if sender is None or client != sender:
            try:
                client.send(message)
            except:
                pass

def handle_client(conn, addr):
    print("New client connected:", addr)
    server_log_event(f"Client connected from {addr}")
    try:
        data = conn.recv(1024).decode()

        if data.startswith("JOIN"):
            username = data.split(" ", 1)[1]
        else:
            conn.close()
            return

        clients.append(conn)
        usernames.append(username)

        print(username, "connected")
        server_log_event(f"{username} joined from {addr}")
        join_msg = f"[{get_time()}] {username} joined the chat"
        save_history(join_msg)
        print(join_msg)
        show_msg_to_all(join_msg.encode(), None)

        while True:
            try:
                data = conn.recv(1024).decode("utf-8")

                if not data:
                    break

                index = clients.index(conn)
                username = usernames[index]

                if data.startswith("MSG"):
                    msg_text = data.split(" ", 1)[1]
                    full_message = f"[{get_time()}] {username}: {msg_text}"
                    save_history(full_message)
                    server_log_event(full_message)
                    print(full_message)
                    show_msg_to_all(full_message.encode("utf-8"), conn)
                elif data.startswith("USERS"):
                    user_list = ", ".join(usernames)
                    response = f"Online users: {user_list}"
                    conn.send(response.encode("utf-8"))
                elif data.startswith("QUIT"):
                    break

            except:
                break

    finally:
        if conn in clients:
            index = clients.index(conn)
            username = usernames[index]
            leave_msg = f"[{get_time()}] {username} left the chat"
            save_history(leave_msg)
            print(leave_msg)
            server_log_event(leave_msg)
            show_msg_to_all(leave_msg.encode(), None)
            clients.remove(conn)
            usernames.remove(username)
        conn.close()
        print("Client disconnected:", addr)
        
def save_history(message):
    with open("convo_history.txt", "a") as file:
        file.write(message + "\n")


while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()