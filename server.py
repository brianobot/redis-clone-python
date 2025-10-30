import socket

from serialize import encode_data, decode_data


HOST = "127.0.0.1"
PORT = 6379

def handle_command(command: str, args: list[str]) -> str:
    if not args:
        args = [" "]
    if command == "PING":
        return "PONG"
    elif command == "ECHO":
        return " ".join(args)
    elif command == "SET":
        
        return "OK"
    return command

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"✅ Server is Listening on {HOST}:{PORT}...")
        conn, addr = s.accept()
        with conn:
            print(f"Connected by {addr}")
            while True:
                data = conn.recv(1024).decode()
                print("Raw DATA: ", data)
                data = decode_data(data)
                
                print(f"DECODED DATA: {data}")
                # cmd, *args = data.split(" ")
                
                # print(f"Cmd = {cmd}, Args = {args}")
                
                # if not data:
                #     break
                
                # response = handle_command(cmd, args)
                # print("Response: ", response)
                # conn.sendall(response.encode())
    

if __name__ == "__main__":
    main()