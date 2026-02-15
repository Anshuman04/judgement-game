import socket

class JudgementClient:
    def __init__(self, name, host="localhost", port=12345, server_ip="127.0.0.1", server_port=12345):
        self.name = name
        self.host = host
        self.port = port
        self.server_ip = server_ip
        self.server_port = server_port
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((self.server_ip, self.server_port))
        self.send_message(f"{self.name}: joined the game")

    def send_message(self, message):
        self.socket.sendall(message.encode("utf-8"))

    def receive_message(self):
        return self.socket.recv(1024).decode("utf-8")

    def close(self):
        self.socket.close()

    def chat_loop(self):
        while True:
            message = input("You: ")
            if message.lower in ["q", "quit", "exit"]:
                break
            self.send_message(message)
            try:
                response = self.receive_message()
                print(f"Server: {response}")
            except:
                print("Server disconnected")
                break
        self.close()

    def __del__(self):
        self.close()

def main(name):
    client = JudgementClient(name)
    client.chat_loop()

if __name__ == "__main__":
    print("Welcome to the game Judgement !!!!\n\n")
    name = input("Enter your name: ")
    main(name)