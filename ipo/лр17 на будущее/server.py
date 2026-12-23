import socket
import re
from protocol import HOST, PORT, send_line, receive_line

def reply(line):
    cmd, _, text = line.partition(' ')
    if cmd == 'QUIT' and not text:
        return 'BYE'
    if not text.strip():
        return 'ERR нужны аргументы'
    if cmd == 'MAX':
        nums = text.split()
        if not all(re.fullmatch(r'[+-]?[0-9]+', n) for n in nums):
            return 'ERR нужны целые числа'
        return str(max(map(int, nums)))
    if cmd == 'ECHO':
        return text
    if cmd == 'CHAT':
        name, _, msg = text.partition(':')
        if not name.strip() or not msg.strip():
            return 'ERR укажите имя и сообщение'
        print(text)
        return input('Ответ: ')
    return 'ERR неизвестная команда'

def main():
    with socket.socket() as server:
        server.bind((HOST, PORT))
        server.listen()
        print('Сервер ожидает:', HOST, PORT, flush=True)
        while True:
            conn, addr = server.accept()
            print('Клиент:', addr)
            conn.settimeout(120)
            try:
                with conn, conn.makefile('rb') as reader:
                    while True:
                        line = receive_line(reader)
                        if line is None:
                            break
                        send_line(conn, reply(line))
                        if line == 'QUIT':
                            break
            except (ValueError, OSError) as error:
                print(error)

if __name__ == '__main__':
    main()
