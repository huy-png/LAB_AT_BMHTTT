import os
import socket

PORT = int(os.getenv("LAB6_PORT", "8080"))


def check(port):
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=3):
            return "OPEN"
    except ConnectionRefusedError:
        return "CLOSED (refused)"
    except OSError as error:
        return f"UNKNOWN ({error})"


if __name__ == "__main__":
    for port in (80, 443, PORT):
        print(f"127.0.0.1:{port}  {check(port)}")
