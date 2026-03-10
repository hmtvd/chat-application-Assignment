Multi-Clients Chat Application


This project implements a multi-client chat application using TCP socket programming.A central server accepts connections from multiple clients and allows them to exchange messages in real time.

This System introduce fundamental Computer Networking concepts:
1. Client–Server architecture
2. TCP socket 
3. Multi-threaded concurrency
4. Reliable message delivery
5. Protocol design



PROJECT STRUCTURE
chat-app/
|--server.py
|--clients.py
|--convo_history.txt
|--server.log
|--README.md



FEATURES

Core Features
1. Multi-client TCP chat server
2. Real-time message broadcasting
3. Username-based chat
4. Join and leave notifications 
5. Graceful client disconnection
6. Supports multiple simultaneous clients

Extra Features
1. Message timestamps
2. Persistent chat history
3. User list command
4. Emoji support
5. Server activity logging


COMUNICATION PROTOCOL

The application uses a simple text-based protocol between clients and server.


CONCURRENCY MODEL

The server uses multi-threading. For every new client create a new thread. Each client is handled independently in its own thread. This allows multiple users to communicate simultaneously.


CHAT HISTORY

All messages are saved in convo_history.txt file.


SERVER LOGGING

Server events are recored in server.log file.



REQUIREMENTS

1. PYTHON(Langauge)
2. Standard python libraries- socket, threading, datetime


HOW TO RUN THE APPLICATION

Step1- Open a terminal and run: server.py

Step2- Open terminal x times for x Clients and run: clients.py every time, then type Username

