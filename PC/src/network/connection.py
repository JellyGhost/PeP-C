import logging
import json

def create_response(message_type, request_id, payload=None):
    if payload is None:
        payload = {}
    if not isinstance(message_type, str):
        raise TypeError("Message type must be a string.")
    if message_type.strip() == "":
        raise ValueError("Message type cannot be empty.")
    if not isinstance(payload, dict):
        raise TypeError("Payload must be a dictionary")
    message = {
        "type": message_type,
        "id": request_id,
        "payload": payload
    }
    return message

def handle_ping(payload):
    return {}

handlers = {
    "ping": handle_ping,
}

response_types = {
    "ping": "pong"
}


def process_message(message): # Only feed previously validated messages, otherwise unexpected errors will occur.
    request_id = message.get("id")
    try:
        handler = handlers.get(message["type"])
        if handler is None:
            payload = {
                "error": True,
                "code": "UNKNOWN_MESSAGE_TYPE",
                "description": "Unknown or invalid message type."
            }
            return create_response("error", request_id, payload)
        result = handler(message["payload"])
        if not isinstance(result, dict):
            payload = {
                "error": True,
                "code": "INTERNAL_ERROR",
                "description": "Message handler suffered an error."
            }
            return create_response("error", request_id, payload)
        response_type = response_types.get(message["type"])
        if response_type is None:
            payload = {
                "error": True,
                "code": "INTERNAL_ERROR",
                "description": "No response type was found."
            }
            return create_response("error", request_id, payload)
        return create_response(response_type, request_id, result)
        
    except Exception:
        payload = {
            "error": True,
            "code": "INTERNAL_ERROR",
            "description": "Message processor suffered an error."
        }
        logging.exception("Message processor suffered an error.")
        return create_response("error", request_id, payload) 
