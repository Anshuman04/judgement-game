import socket
import threading

class JudgementServer:
    def __init__(self, host="localhost", port=12345):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((self.host, self.port))
        self.server_socket.listen(7)
        self.clients = []
        
        self._accept_connections = True

    @property
    def is_accepting_connections(self):
        return self._accept_connections
    
    def stop_accepting_connections(self):
        self._accept_connections = False
    
    def start(self):
        print(f"Server is listening on {self.host}:{self.port}")
        while self.is_accepting_connections:
            client_socket, client_address = self.server_socket.accept()
            client_thread = threading.Thread(target=self.handle_client, args=(client_socket, client_address))
            client_thread.start()

    def handle_client(self, client_socket, client_address):
        while True:
            try:
                client_message = client_socket.recv(1024).decode("utf-8")
                print(f"Received message from {client_address}: {client_message}")
                if client_message.lower() in ["q", "quit", "exit"]:
                    break
                server_message = input("You: ")
                client_socket.sendall(server_message.encode("utf-8"))
            except:
                break
        client_socket.close()
        print(f"Client {client_address} disconnected")
        

def main():
    server = JudgementServer()
    server.start()

if __name__ == "__main__":
    main()
