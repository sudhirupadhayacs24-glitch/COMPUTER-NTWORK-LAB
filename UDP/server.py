import socket

serverPort = 12000

serverSocket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
serverSocket.bind(("127.0.0.1", serverPort))

print("The server is ready to receive")

while True:
    data, clientAddress = serverSocket.recvfrom(2048)

    filename = data.decode()

    try:
        with open(filename, "r") as file:
            filecontents = file.read(2048)

        serverSocket.sendto(filecontents.encode(), clientAddress)

    except FileNotFoundError:
        serverSocket.sendto(b"File not found", clientAddress)