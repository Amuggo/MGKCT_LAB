import json
import subprocess
from urllib.error import URLError
from datetime import date
from math import isfinite
from pathlib import Path
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.parse import urljoin, urlsplit
from urllib.error import HTTPError
from xml.etree import ElementTree as ET
from http.server import HTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from make_data import make

base = 'http://127.0.0.1:8000/'

def fetch(url):
    with urlopen(url, timeout=8) as r:
        raw = r.read(1000001)
        if len(raw) > 1000000:
            raise ValueError('Слишком большой ответ')
        enc = r.headers.get_content_charset() or 'utf8'
        return raw.decode(enc), r.url, r.status

def totals(rows):
    if not isinstance(rows, list):
        raise ValueError('Нужен список')
    sums = {}
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError('Неверная запись')
        for key in ('group', 'name'):
            s = row.get(key)
            if not isinstance(s, str) or not s.strip():
                raise ValueError('Нет поля ' + key)
        g, v = row['group'], row.get('value')
        if type(v) not in (float, int) or not isfinite(v):
            raise ValueError('Неверное значение')
        sums[g] = sums.get(g, 0) + v
    return sums or 'Нет данных'

# 2
def xml_rows(text):
    root = ET.fromstring(text)
    if root.tag != 'catalog':
        raise ValueError('Нет каталога')
    return [dict(name=e.findtext('name'), group=e.get('group'),
                 value=float(e.findtext('value') or 'nan'))
            for e in root.findall('item')]

def compare():
    a = json.loads(fetch(base + 'items.json')[0])
    b = xml_rows(fetch(base + 'items.xml')[0])
    x, y = totals(a), totals(b)
    print('JSON:', x, 'XML:', y, 'Совпадают:', a == b)
    assert a == b and x == y
    return x

# 3
class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        ref = dict(attrs).get('href')
        if tag == 'a' and ref:
            url = urljoin(self.url, ref)
            if urlsplit(url).scheme in ('http', 'https'):
                self.links.add(url)

def links(text, url):
    parser = Links()
    parser.url, parser.links = url, set()
    parser.feed(text)
    return sorted(parser.links)

# 4
def external():
    urls = {'html': 'https://example.org/',
            'json': 'https://api.github.com/repos/python/cpython',
            'xml': 'https://www.w3schools.com/xml/note.xml'}
    result = {}
    for fmt, addr in urls.items():
        info = result[fmt] = dict(date=str(date.today()))
        try:
            try:
                text, url, status = fetch(addr)
            except HTTPError:
                raise
            except URLError:
                raw = subprocess.check_output(
                    ['curl.exe', '-fsS', '--max-time', '10',
                     '-w', '\n%{http_code}', addr])
                text, code = raw.decode().rsplit('\n', 1)
                url, status = addr, int(code)
            info['status'] = status
            Path('external.' + fmt).write_text(text, 'utf8')
            if fmt == 'html':
                data = links(text, url)
            elif fmt == 'json':
                obj = json.loads(text)
                data = [obj['full_name'], obj['html_url']]
            else:
                root = ET.fromstring(text)
                keys = ['to', 'from', 'heading', 'body']
                data = [root.findtext(k) for k in keys]
                if not all(data):
                    raise ValueError('Нет поля XML')
            info['data'] = data
        except (OSError, subprocess.CalledProcessError,
                ValueError, KeyError, TypeError,
                ET.ParseError) as error:
            info['error'] = str(error)
        print(fmt, info)
    return result

def main():
    make()
    handler = partial(SimpleHTTPRequestHandler, directory='data')
    with HTTPServer(('127.0.0.1', 8000), handler) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        result = {'orders': compare()}
        text, url, _ = fetch(base + 'index.html')
        result['links'] = links(text, url)
        for ext in ('.json', '.xml'):
            for link in result['links']:
                if urlsplit(link).path.endswith(ext):
                    print(ext, link)
        make(True)
        result['extended'] = compare()
        print(totals([]))
        for test in (lambda: json.loads('{'),
                     lambda: xml_rows('<'),
                     lambda: totals([{}]),
                     lambda: fetch(base + 'missing.json')):
            try:
                test()
            except (ValueError, ET.ParseError, HTTPError) as e:
                print(type(e).__name__, e)
        server.shutdown()
    result['external'] = external()
    out = json.dumps(result, ensure_ascii=False, indent=2)
    Path('result.json').write_text(out, 'utf8')

if __name__ == '__main__':
    main()
