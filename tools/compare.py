"""Показує переклад поруч з англійським текстом і перевіряє його.

    python tools/compare.py "C:\\...\\steamapps\\common\\Roadwarden"

Англійський текст береться з вашої копії гри. Скрипт складає теку compare/ (вона не потрапляє до git, не викладайте її):
у кожному файлі - хеш рядка, оригінал, переклад. Правити треба файли game/tl/ukrainian/*.json, шукаючи рядок за хешем.
Без теки гри скрипт лише перевіряє позначки. Потрібен Python 3.
"""
import collections, glob, hashlib, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LITERAL = re.compile(r'''\#[^\n]*|"""(?:[^\\]|\\.)*?"""|"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*\'''', re.S)
ESCAPES = {'n': '\n', 't': '\t', '"': '"', "'": "'", '\\': '\\', ' ': ' ', '%': '%'}
MARKUP = re.compile(r'\{[^}]*\}|(?<!\[)\[[a-z_0-9!]+\]|%[sd]')
OFF = ' (disabled)'


def key(s):
    """Той самий хеш, що й у game/ukrainian.rpy."""
    return hashlib.sha1(re.sub(r'\s+', ' ', s).strip().encode('utf-8')).hexdigest()[:16]


def unescape(s):
    def one(m):
        c = m.group(1)
        return chr(int(c[1:], 16)) if len(c) == 5 else ESCAPES.get(c, '\\' + c)
    return re.sub(r'\\(u[0-9a-fA-F]{4}|.)', one, s, flags=re.S)


def english(folder):
    """{хеш: англійський рядок} з файлів .rpy гри."""
    found = {}
    for path in glob.glob(os.path.join(glob.escape(folder), 'game', '**', '*.rpy'), recursive=True):
        if os.path.basename(path) == 'ukrainian.rpy':
            continue
        for m in LITERAL.finditer(open(path, encoding='utf-8-sig').read()):
            t = m.group(0)
            if t[0] == '#':
                continue
            s = unescape(t[3:-3] if t.startswith('"""') else t[1:-1]).replace('\\\n', '')
            s = re.sub(r'\n[ \t]*\n\s*', '\n\n', s).strip()
            for v in (s, re.sub(r'^(\([a-z]+\) )?- ', '', s)):
                found.setdefault(key(v), v)
                if v.endswith(OFF):
                    found.setdefault(key(v[:-len(OFF)]), v[:-len(OFF)])
    return found


def problems(en, uk):
    r = []
    if uk.count('⟨') != uk.count('⟩'):
        r.append('незакрита позначка ⟨…⟩')
    if en is not None:
        a = collections.Counter(MARKUP.findall(en))
        b = collections.Counter(MARKUP.findall(re.sub(r'⟨\[\w+\]\|', '⟨', uk)))
        if '⟨[' in uk:
            b['[custom2]'] = a['[custom2]']   # слово «день», його замінює позначка
        if +a != +b:
            r.append('інші теги чи змінні: бракує %s, зайві %s' % (list((a - b).elements()), list((b - a).elements())))
    return r


def main():
    source = english(sys.argv[1]) if len(sys.argv) > 1 else {}
    if len(sys.argv) > 1 and not source:
        sys.exit('У цій теці немає файлів .rpy гри: ' + sys.argv[1])
    out = os.path.join(ROOT, 'compare')
    total = known = bad = 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'game', 'tl', 'ukrainian', '[0-9]*.json'))):
        name = os.path.basename(path)
        rows = []
        for k, uk in json.load(open(path, encoding='utf-8')).items():
            en = source.get(k)
            total += 1
            known += en is not None
            for p in problems(en, uk):
                bad += 1
                print('%s %s: %s' % (name, k, p))
            rows.append('%s\nEN: %s\nUK: %s\n' % (k, en if en is not None else '(складається під час гри)', uk))
        if source:
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, name[:-5] + '.txt'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(rows))
    print('рядків %d, помилок %d' % (total, bad) + (', оригінал знайдено для %d; дивіться теку compare' % known if source else ''))
    sys.exit(bool(bad))


main()
