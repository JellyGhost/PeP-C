import socket
import logging

logging.basicConfig(level=logging.INFO)
host_target = '0.0.0.0'
host_port = 8765

def process(line, client_socket, client_address):
    decoded_line = line.decode("utf-8").strip()
    logging.info("Processing line from %s: %s", client_address, decoded_line)
    if decoded_line == "ping":
        response = "pong\n"
        client_socket.sendall(response.encode("utf-8"))
        logging.info("Sent pong response to %s.", client_address)

def handle_client(client_socket, client_address):
    try:
        # Receive data from the client
        buffer = bytearray()
        while True:
            data = client_socket.recv(1024)
            if not data:
                if buffer:
                    logging.warning("Discarding incomplete data from %s.", client_address)
                break
    
    
            buffer.extend(data)
            # Find the end of the line in the buffer
            end_index = buffer.find(b'\n')
    
            # Process each complete line in the buffer if there is a new line character and it fits within the length constraints
            while end_index != -1:
                line = buffer[:end_index]
                
                if len(line) > 64 * 1024:   # 64 KB, configurable later
                    logging.warning("Received line exceeds maximum length from %s. Closing connection.", client_address)
                    raise ValueError("Line exceeds maximum length.")
                elif len(line) == 0:
                    logging.warning("Received empty line from %s. Discarding line.", client_address)
                else:
                    #If no errors, process the line
                    process(line, client_socket, client_address)
                del buffer[:end_index + 1]

                #Update the end_index for the next iteration
                end_index = buffer.find(b'\n')
    
    
            if len(buffer) > 64 * 1024:   # 64 KB, configurable later
                logging.warning("Buffer exceeds maximum length from %s. Closing connection.", client_address)
                raise ValueError("Buffer exceeds maximum length.")
    
    except UnicodeDecodeError:
        logging.error("Received data from %s could not be decoded. Closing connection.", client_address)

    except ValueError as ve:
        logging.error("Error processing data from %s: %s", client_address, ve)
       
    finally:
        client_socket.close()
        logging.info("Connection from %s has been closed.", client_address)

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host_target, host_port))
    server_socket.listen(5)
    while True:
        # Establish a connection with the client
        client_socket, client_address = server_socket.accept()
        logging.info("Connection from %s has been established.", client_address)
        handle_client(client_socket, client_address)