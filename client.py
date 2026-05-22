import socket

def start_client():
  
    host = "127.0.0.1" 
    port = 2023

    
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
  
        client_socket.connect((host, port))
        
        

        while True:
            
            message = input("Ви: ")
            
    
            if not message: 
                continue

            
            client_socket.sendall(message.encode("utf-8"))
            data = client_socket.recv(1024)
            if not data:
                print("Сервер розірвав з'єднання.")
                break
            
            print(f"Сервер відповів: {data.decode('utf-8')}")
    except Exception as e:
        print(f"Виникла помилка: {e}")
    
    client_socket.close()

start_client()