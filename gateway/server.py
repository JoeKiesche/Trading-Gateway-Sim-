import socket

from gateway.client_handler import handle_client
from gateway.config import Config


def main() -> None:
    config = Config()

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        server_socket.bind((config.HOST, config.PORT))
        server_socket.listen(config.BACKLOG)

        print("=" * 50)
        print(" Joe's Trading Platform")
        print(" Trading Gateway")
        print("=" * 50)
        print(f"Listening on {config.HOST}:{config.PORT}")
        print("Waiting for incoming connections...")
        print("=" * 50)

        while True:
            client_socket, client_address = server_socket.accept()

            handle_client(
                client_socket=client_socket,
                client_address=client_address,
                config=config,
            )

    except KeyboardInterrupt:
        print("\nShutdown requested. Stopping gateway...")

    finally:
        server_socket.close()
        print("Gateway stopped.")


if __name__ == "__main__":
    main()

# /*
# server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# server.bind((config.HOST, config.PORT))

# server.listen(5)

# while True:
#     client, addr = server.accept()
#     print(client.recv(Config.BUFFER_SIZE).decode())
#     client.send('trading gateway connected' .encode())
