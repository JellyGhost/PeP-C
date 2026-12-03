import logging
import socket
from app import setup_logging

# host_target = '192.168.1.201'  # Replace with the actual host address once we add configuration
# host_port = 8765

def connect_to_server(host_target, host_port):
    socket_client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        socket_client.settimeout(5)
        socket_client.connect((host_target, host_port))
    except Exception:
        socket_client.close()
        raise
    return socket_client

def send_message(socket_client, message):
    if not isinstance(message, str):
        raise TypeError("Message must be a string.")
    if not message:
        raise ValueError("Message cannot be empty.")
    elif not message.endswith("\n"):
        message += "\n"
    message_bytes = message.encode("utf-8")
    socket_client.sendall(message_bytes)


def receive_message(socket_client, buffer):
    decoded_line = None
    while not decoded_line:
        while b'\n' not in buffer:
            
            data = socket_client.recv(4096)
            if not data:
                raise ConnectionError("Connection closed by the server.")
            
            buffer.extend(data)
        
        end_index = buffer.find(b'\n')
        line = buffer[:end_index]

        if len(line) > 64 * 1024:   # 64 KB, configurable later
            raise ValueError("Line exceeds maximum length.")
        
        del buffer[:end_index + 1]

        if len(buffer) > 64 * 1024 and b'\n' not in buffer:   # 64 KB, configurable later
            raise ValueError("Buffer exceeds maximum length.")
        
        decoded_line = line.decode("utf-8")
    return decoded_line

setup_logging()  # Initialize logging before any operations
socket_client = connect_to_server('192.168.1.201', 8765)
socket_client.settimeout(None)
logging.info("Connected to server at %s:%d", '192.168.1.201', 8765)
try:
    send_message(socket_client, "ping")
    logging.info("Sent ping message to server.")
    buffer = bytearray()
    response = receive_message(socket_client, buffer)
    if response == "pong":
        logging.info("Received pong response from server.")
    else:
        logging.error("Unexpected response from server: %s", response)
        raise ValueError("Unexpected response from server.")
finally:
    socket_client.close()
    logging.info("Closed connection to server.")
