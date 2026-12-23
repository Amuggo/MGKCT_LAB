import socket
from protocol import HOST, PORT, send_line, receive_line

def main():
    with socket.create_connection((HOST, PORT), 5) as sock:
        sock.settimeout(120)
        print('Сервер:', sock.getpeername())
        with sock.makefile('rb') as reader:
            while True:
                line = input('Команда: ')
                send_line(sock, line)
                answer = receive_line(reader)
                if answer is None:
                    break
                print(answer)
                if line == 'QUIT':
                    break

if __name__ == '__main__':
    try:
        main()
    except (OSError, EOFError, ValueError) as e:
        print('Обмен прерван:', e)
