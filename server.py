import socket
import threading

def client_handler(connect, adress):
    todolist=[]
    print(f"[НОВЕ З'ЄДНАННЯ] {adress} підключився.")
    while True:
        try:
            data = connect.recv(1024)
            if not data:
                break
            
            message = data.decode("utf-8")
            command=message.strip()
            if command.startswith('/add'):
                task=command[4:]
                todolist.append(task)
                pos=todolist.index(task)
                o="Завдання "+ task +" додано за номером "+str(pos)
                connect.sendall(o.encode("utf-8"))
            elif command=="/list":
                if not todolist:
                    o="Список завдань порожній"
                else:
                    o = "Твій список задач:\n" + "\n".join(todolist)
                connect.sendall(o.encode("utf-8"))

            elif command.startswith("/del"):
                task=command[4:]
                if task in todolist:
                    pos = todolist.index(task)
                    todolist.pop(pos)
                    o = "Завдання " + task + " успішно видалено"
                else:
                    o = "Помилка: Завдання '" + task + "' не знайдено в списку"
                connect.sendall(o.encode("utf-8"))
            else: 
                o="..."

            
            
            
        except ConnectionResetError:
            break
        except Exception as e:
            print(f"Помилка при роботі з {adress}: {e}")
            break
    
    print(f"[ВІДКЛЮЧЕНО] {adress} пішов.")
    connect.close()

def start_server():
    
    obj = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    

    
    obj.bind(("0.0.0.0", 2023))
    obj.listen(10)
    print("Сервер запущено... ")
    
    while True:
        
        connect, adress = obj.accept()
        
        
        thread = threading.Thread(target=client_handler, args=(connect, adress))
        thread.start()


start_server()