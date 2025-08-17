import socket
import json
from pymongo import MongoClient


client = MongoClient('mongodb://localhost:27017/')
db = client['chat_database']
collection = db['entries']


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 5000))
server_socket.listen(5)

print("Socket-Server läuft auf Port 5000...")

while True:

    client_socket, addr = server_socket.accept()
    print('Verbindung von', addr)

    data = client_socket.recv(1024).decode()
    form_data = json.loads(data)

    collection.insert_one(form_data)

    print("Daten erfolgreich in MongoDB gespeichert:", form_data)

    client_socket.close()
