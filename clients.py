import socket
import threading

HOST = "127.0.0.1"
PORT = 5002

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive():
    while True:
        try:
            message = client.recv(1024).decode("utf-8")
            if not message:
                break
            print(message)
        except:
            break

def send():
    username = input("Enter username: ")
    client.send(f"JOIN {username}".encode())

    while True:
        msg = input()

        if msg.lower() == "quit":
            client.send("QUIT".encode())
            client.close()
            print("You left the chat")
            break
        elif msg == "/users":
            client.send("USERS".encode("utf-8"))
            continue
        client.send(f"MSG {msg}".encode("utf-8"))

threading.Thread(target=receive).start()
threading.Thread(target=send).start()