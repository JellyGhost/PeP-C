import json
import logging
from app import setup_logging
from network.client import send_message, receive_message

setup_logging()
request_id = 0
receive_buffer = bytearray()

expected_response_type = {
    "ping": "pong"
}

def create_message(message_type, payload=None):
    global request_id
    if not isinstance(message_type, str):
        raise TypeError("Message type must be a string.")
    if payload is None:
        payload = {}
    if not isinstance(payload, dict):
        raise TypeError("Payload must be a dictionary.")

    request_id += 1
    message = {
        "type": message_type,
        "id": request_id,
        "payload": payload
    }
    return message

def parse_message(message):
    if not isinstance(message, str):
        logging.error("Message must be a string.")
        return None
    try:
        parsed = json.loads(message)
    except json.JSONDecodeError:
        logging.exception("Failed to decode JSON message: %s", message)
        return None
    if not isinstance(parsed, dict):
        logging.error("Parsed message must be a dictionary.")
        return None
    if not isinstance(parsed.get("type"), str):
        logging.error("Message must contain a 'type' field.")
        return None
    elif not isinstance(parsed.get("id"), int):
        logging.error("Message must contain an 'id' field.")
        return None
    elif isinstance(parsed.get("id"), bool):
        logging.error("Message 'id' field must be an integer, not a boolean.")
        return None
    elif parsed.get("id") <= 0:
        logging.error("Message 'id' field must be a positive integer.")
        return None
    elif not isinstance(parsed.get("payload"), dict):
        logging.error("Message must contain a 'payload' field.")
        return None
    return parsed

def send_request(socket_client, message_type, payload=None, timeout=10):
    if timeout <= 0:
            raise ValueError("Timeout must be a positive number.")
    
    request_message = create_message(message_type, payload)
    request_id = request_message["id"]
    request_json = json.dumps(request_message)
    send_message(socket_client, request_json)

    socket_prev_timeout = socket_client.gettimeout()
    socket_client.settimeout(timeout)

    try:
        received_message = receive_message(socket_client, receive_buffer)
        parsed_message =parse_message(received_message)

        if parsed_message is None:
            logging.error("Failed to parse received message: %s", received_message)
            raise ValueError("Failed to parse received message.")
        parsed_message_id = parsed_message.get("id")

        if parsed_message.get("id") != request_id:
            logging.error("Received response ID %s does not match request ID %s", parsed_message_id, request_id)
            raise ValueError("Response ID does not match request ID.")

        expected_type = expected_response_type.get(message_type)

        if expected_type is not None and parsed_message.get("type") != expected_type:
            raise ValueError("Unexpected response type.")

        return parsed_message
    finally:
        socket_client.settimeout(socket_prev_timeout)

