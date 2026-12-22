HOST, PORT = '127.0.0.1', 50007
MAX_BYTES = 4096

def send_line(sock, text):
    raw = text.encode('utf8')
    if len(raw) > MAX_BYTES or b'\n' in raw:
        raise ValueError('Неверная длина или перенос строки')
    sock.sendall(raw + b'\n')

def receive_line(reader):
    raw = reader.readline(MAX_BYTES + 2)
    if not raw:
        return None
    if not raw.endswith(b'\n') or len(raw) > MAX_BYTES + 1:
        raise ValueError('Ошибка длины сообщения')
    return raw[:-1].decode('utf8')
