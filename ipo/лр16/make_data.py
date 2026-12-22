import json
from pathlib import Path
from xml.etree import ElementTree as ET

def make(extra=False):
    rows = [('Alpha', 10, 'A'), ('Beta', 20, 'B'),
            ('Gamma', 30, 'A')]
    if extra:
        rows += [('Delta', 15, 'B'), ('Omega', 5, 'A')]
    folder = Path('data')
    folder.mkdir(exist_ok=True)
    root = ET.Element('catalog')
    data = []
    for name, value, group in rows:
        data.append(dict(name=name, value=value, group=group))
        node = ET.SubElement(root, 'item', group=group)
        ET.SubElement(node, 'name').text = name
        ET.SubElement(node, 'value').text = str(value)
    ET.ElementTree(root).write(folder / 'items.xml')
    (folder / 'items.json').write_text(json.dumps(data))
    html = ('<a href="items.json">JSON</a>'
            '<a href="items.xml">XML</a>'
            '<a href="items.json">JSON</a>'
            '<a href="mailto:teacher@example.org">Email</a>')
    (folder / 'index.html').write_text(html)

if __name__ == '__main__':
    make()
