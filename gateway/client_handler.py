import socket

from gateway.config import Config
from gateway.protocol import (
    EMPTY_ORDER_MESSAGE,
    ORDER_RECIVED_MESSAGE,
    WELCOME_MESSAGE,
)

def handle_client(
    client_socket: socket.socket,
    client_address: tuple[str, int],
    config: Config,
) -> None:
    client_ip, client_port = client_address

    print(f"Connection accepted from {client_ip}:{client_port}")

    try:
        client_socket.sendall(WELCOME_MESSAGE.encode("utf-8"))

        raw_data = client_socket.recv(config.BUFFER_SIZE)

        if not raw_data:
            print(f"Client {client_ip}:{client_port} disconnected without sending data")
            return

        message = raw_data.decode("utf-8").strip()

        if not message:
            client_socket.sendall(EMPTY_ORDER_MESSAGE.encode("utf-8"))
            return

        print(f"Message received from {client_ip}:{client_port}: {message}")

        client_socket.sendall(ORDER_RECIVED_MESSAGE.encode("utf-8"))

    except UnicodeDecodeError:
        print(f"Invalid text received from {client_ip}:{client_port}")
        client_socket.sendall(b"ERROR: INVALID ENCODING\n")

    except ConnectionError as error:
        print(f"Connection error for {client_ip}:{client_port}: {error}")

    finally:
        client_socket.close()
        print(f"Connection closed for {client_ip}:{client_port}")
