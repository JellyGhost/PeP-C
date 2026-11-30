import socket
import logging
from app import setup_logging

setup_logging(logging.INFO)

host_target = '0.0.0.0'
host_port = 8765

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host_target, host_port))
server_socket.listen(5)

while True:
    client_socket, client_address = server_socket.accept()
    logging.info("Connection from %s has been established.", client_address)

    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            logging.info("Received data from %s: %s", client_address, data.decode("utf-8"))  
            if data.decode("utf-8").strip() == "ping":
                client_socket.sendall(b"pong")
    finally:
        client_socket.close()
        logging.info("Connection from %s has been closed.", client_address)
