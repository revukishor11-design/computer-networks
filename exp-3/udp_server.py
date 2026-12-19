import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("127.0.0.1", 12345))
print("UDP Server is running...")
print("Waiting for client messages...")
try:
    while True:
        message, client_address = server_socket.recvfrom(1024)
        print("Client:", message.decode())
        print("Client Address:", client_address)
        server_socket.sendto(b"Message received by UDP Server", client_address)
finally:
    server_socket.close()
