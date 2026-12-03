import sys
import time
import logging

from app import initialize
from network.client import connect_to_server, send_request

host_target = "192.168.1.201"
host_port = 8765


def main():
    socket_client = None

    try:
        initialize()

        while True:
            if socket_client is None:
                connection_status = "DISCONNECTED"
                logging.info("Connection status: %s", connection_status)
                logging.info("Attempting to connect to PC...")

                try:
                    socket_client = connect_to_server(host_target, host_port)
                    connection_status = "CONNECTED"
                    logging.info("Connection status: %s", connection_status)
                except OSError as e:
                    logging.warning("Unable to connect to PC: %s", e)
                    time.sleep(5)
                    continue

            try:
                response = send_request(socket_client, "ping", timeout=5)

                if response.get("type") != "pong":
                    raise ConnectionError("Unexpected ping response")

                logging.info("PC connection healthy")

            except (OSError, ValueError, ConnectionError) as e:
                logging.warning("PC connection lost: %s", e)
                socket_client.close()
                socket_client = None
                time.sleep(5)
                continue

            time.sleep(2)

    except KeyboardInterrupt:
        logging.info("Application shutting down.")
        
    except Exception:
        logging.exception("Application encountered an unexpected error.")
        return 1

    finally:
        if socket_client is not None:
            socket_client.close()
            logging.info("PC connection closed")

    return 0

if __name__ == "__main__":
    sys.exit(main())