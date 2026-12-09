
import socket

serverName = "127.0.0.1"
serverPort = 12533

clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

filename = input("Enter file name: ")
clientSocket.send(filename.encode())

filecontents = clientSocket.recv(1024).decode()
print("From Server:", filecontents)

clientSocket.close()
