import socket

HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)
try:
    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    # Enter domain name
    domain = input("Enter domain name: ")

    # Send domain name to server
    client_socket.sendall(domain.encode())

    # Receive IP address from server
    response = client_socket.recv(1024).decode()

    print("DNS Response:", response)
except ConnectionRefusedError:
    print("error dns server is not running")
except OSError as error:
    print("network error",error)
finally:
    # Close connection
    client_socket.close()