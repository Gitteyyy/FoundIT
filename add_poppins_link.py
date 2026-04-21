from pathlib import Path
import re

root = Path('.')
link = '    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">\n'
pattern = 'https://fonts.googleapis.com/css2?family=Poppins'
modified = []

for path in sorted(root.glob('*.html')):
    text = path.read_text(encoding='utf-8')
    if pattern in text:
        continue
    if 'style.css' not in text:
        continue
    lines = text.splitlines(True)
    inserted = False
    for i, line in enumerate(lines):
        if '<title>' in line.lower() and not inserted:
            lines.insert(i + 1, link)
            inserted = True
            break
    if not inserted:
        for i, line in enumerate(lines):
            if 'style.css' in line and not inserted:
                lines.insert(i, link)
                inserted = True
                break
    if inserted:
        path.write_text(''.join(lines), encoding='utf-8')
        modified.append(str(path))

print('modified:', modified)
