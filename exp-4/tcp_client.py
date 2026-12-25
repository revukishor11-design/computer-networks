import os
import socket
import struct
import sys

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5001
if len(sys.argv) > 1:
    file_path = sys.argv[1].strip().strip('"')
else:
    file_path = os.path.abspath(__file__)
if not os.path.isfile(file_path):
    print("File not found.")
    raise SystemExit
filename_bytes = os.path.basename(file_path).encode("utf-8")
if len(filename_bytes) > 65535:
    print("Filename is too long.")
    raise SystemExit
file_size = os.path.getsize(file_path)
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((SERVER_HOST, SERVER_PORT))
    print("Connected to TCP server.")
    client.sendall(struct.pack("!H", len(filename_bytes)))
    client.sendall(filename_bytes)
    client.sendall(struct.pack("!Q", file_size))
    with open(file_path, "rb") as input_file:
        while True:
            chunk = input_file.read(4096)
            if not chunk:
                break
            client.sendall(chunk)
    print("Server:", client.recv(1024).decode("utf-8"))
print("File transfer completed.")
