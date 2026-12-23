import socket
import subprocess as sp
import sys
from protocol import HOST, PORT, receive_line

def connect():
    return socket.create_connection((HOST, PORT), 4)

try:
    with connect():
        raise RuntimeError('Остановите сервер перед тестом')
except ConnectionRefusedError:
    print('До запуска сервера: отказ в подключении')

proc = sp.Popen([sys.executable, '-X', 'utf8', 'server.py'],
                stdin=sp.PIPE, stdout=sp.PIPE, encoding='utf8')
try:
    assert proc.stdout.readline()
    proc.stdin.write('Привет!\nПолучил.\nДо встречи!\n')
    proc.stdin.flush()
    with connect() as sock, sock.makefile('rb') as reader:
        print('Сервер:', sock.getpeername())
        sock.sendall(b'MAX 2 9 4\nMAX\nMAX 1 x\n')
        for cmd in ['MAX 2 9 4', 'MAX', 'MAX 1 x']:
            print(cmd, '->', receive_line(reader))
        for cmd in ['ECHO Привет', 'CHAT Илья: Привет!',
                    'CHAT Илья: Получили файл?',
                    'CHAT Илья: Пока!', 'QUIT']:
            raw = (cmd + '\n').encode()
            sock.sendall(raw[:6])
            sock.sendall(raw[6:])
            print(cmd, '->', receive_line(reader))
        assert receive_line(reader) is None
    with connect():
        print('Отключение без QUIT')
    with connect() as sock, sock.makefile('rb') as reader:
        sock.sendall(b'MAX -5 -1\nQUIT\n')
        print('Следующий клиент:', receive_line(reader),
              receive_line(reader))
finally:
    proc.terminate()
    proc.wait()
