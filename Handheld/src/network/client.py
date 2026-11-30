import socket
import logging
from app import setup_logging

setup_logging(logging.INFO)

socket_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
host_target = '192.168.1.201'  # Replace with the actual host address once we add configuration
host_port = 8765
socket_client.settimeout(5)

socket_client.connect((host_target, host_port))

message = "ping\n"
socket_client.sendall(message.encode("utf-8"))

try:
    response = socket_client.recv(1024)
    buffer = bytearray(response)
    if response:
        if response.decode("utf-8").strip() == "pong":
            logging.info("Received pong response from server.")
    else:
        logging.warning("No response received from server.")
finally:
    socket_client.close()
    logging.info("Connection to server has been closed.")