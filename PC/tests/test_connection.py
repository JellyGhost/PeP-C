from src.network.connection import process_message, handlers, response_types

def test_process_message_ping():
    message = {
        "type": "ping",
        "id": 1,
        "payload": {}
    }
    response = process_message(message)

    assert response.get("type") == "pong", "type != pong"
    assert response.get("id") == 1, "id is incorrect"
    assert response.get("payload") == {}, "payload is incorrect"

def test_process_message_unknown_type():
    message = {
        "type": "banana",
        "id": 1,
        "payload": {}
    }
    response = process_message(message)

    assert response.get("type") == "error", "type != error"
    assert response.get("id") == 1, "id is incorrect"

    payload = response.get("payload")

    assert payload.get("code") == "UNKNOWN_MESSAGE_TYPE"
    assert payload.get("error") is True, "Incorrect error value"
    assert isinstance(payload.get("description"), str), "description is not a string"

def test_process_message_invalid_handler_result():
    original_handler = handlers["ping"]
    try:
        def brokentest(payload):
            return []

        handlers["ping"] = brokentest

        response = process_message({
                                    "type":"ping",
                                    "id": 1,
                                    "payload":{}})
    finally:
        handlers["ping"] = original_handler

        assert response.get("type") == "error"
        assert response.get("id") == 1

        payload = response.get("payload")
        
        assert payload.get("code") == "INTERNAL_ERROR"
        assert payload.get("error") is True, "Incorrect error value"
        assert isinstance(payload.get("description"), str), "description is not a string"

def test_process_message_missing_response_type():
    original_response_type = response_types["ping"]
    try:
        response_types.pop("ping")
        message = {
            "type": "ping",
            "id": 1,
            "payload": {}
        }
        response = process_message(message)
    finally:
        response_types["ping"] = original_response_type

    assert response.get("type") == "error"
    assert response.get("id") == 1

    payload = response.get("payload")

    assert payload.get("code") == "INTERNAL_ERROR"
    assert payload.get("error") is True, "Incorrect error value"
    assert isinstance(payload.get("description"), str), "description is not a string"

def test_process_message_handler_exception():
    original_handler = handlers["ping"]
    try:
        def broken_handler(payload):
            raise RuntimeError("Simulated Handler Failure")
        handlers["ping"] = broken_handler
        message = {
                    "type": "ping",
                    "id": 1,
                    "payload": {}
                }
        response = process_message(message)
    finally:
        handlers["ping"] = original_handler

    assert response.get("type") == "error"
    assert response.get("id") == 1

    payload = response.get("payload")
    
    assert payload.get("code") == "INTERNAL_ERROR"
    assert payload.get("error") is True, "Incorrect error value"
    assert isinstance(payload.get("description"), str), "description is not a string"


        
