from urllib.parse import urlsplit, urlunsplit, urljoin
from urllib.parse import urlencode, parse_qsl
from urllib.parse import quote_plus, unquote_plus

url = ('https://example.org:8443/catalog/items'
       '?tag=python&tag=study&page=1&note=#info')
p = urlsplit(url)
print(url)
print(*p, sep='\n')
print(p.hostname, p.port)
restored = urlunsplit(p)
print(restored, urlsplit(restored) == p)

base = 'https://example.org/course/topic/'
ref = './test.html'
for root in (base, base.rstrip('/')):
    result = urljoin(root, ref)
    host = urlsplit(result).hostname
    print(root, ref, result, host, host == p.hostname)

q = 'словарь ключ значение'
pairs = [('q', q), ('tag', 'python'),
         ('tag', 'study'), ('note', '')]
query = urlencode(pairs)
decoded = parse_qsl(query, keep_blank_values=True)
print(pairs, query, decoded, decoded == pairs, sep='\n')
print(quote_plus(q), unquote_plus(quote_plus(q)))

def set_parameter(url, key, value):
    parts = urlsplit(url)
    old = parse_qsl(parts.query, keep_blank_values=True)
    new = [(k, v) for k, v in old if k != key]
    new.append((key, value))
    return parts._replace(query=urlencode(new)).geturl()

new = urlsplit(set_parameter(url, 'limit', '10'))
new = new._replace(fragment='')
print(new.geturl())
params = parse_qsl(new.query, keep_blank_values=True)
assert [v for k, v in params if k == 'limit'] == ['10']
assert [v for k, v in params if k == 'tag'] == ['python', 'study']
print('limit — 1, tag — 2')
try:
    print(urlsplit('https://example.org:abc').port)
except ValueError:
    print('Неверный порт: ValueError')
print('Схема отсутствует:', not urlsplit('example.org').scheme)
print('Пустой запрос:', parse_qsl(''))
print(set_parameter('?limit=1&limit=2', 'limit', '10'))
