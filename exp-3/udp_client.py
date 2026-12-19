import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_address = ("127.0.0.1", 12345)
print("UDP Client Started")
try:
    while True:
        message = input("Enter message (exit to quit): ")
        if message.lower() == "exit":
            break
        client_socket.sendto(message.encode(), server_address)
        response, _server = client_socket.recvfrom(1024)
        print("Server Response:", response.decode())
finally:
    client_socket.close()
