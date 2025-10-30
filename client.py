import socket

HOST = "127.0.0.1"
PORT = 6379


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        while True:
            message = input("Enter message: ")
            s.sendall(message.encode())
            response = s.recv(1024)
            print(f"{response = }")
        
    

if __name__ == "__main__":
    main()