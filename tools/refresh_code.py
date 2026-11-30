#!/usr/bin/env python3
"""Обновить общий код в готовых страницах без кода преподавателя.

Нужен, когда меняются только «крючки» безопасности в tools/apply.py или загрузчик tools/patches/loader.js,
а полная пересборка (apply.py) недоступна. Уроки зашифрованы и не трогаются:
  1. к общим файлам кода platform/assets/app-*.js применяются ещё не наложенные крючки apply.py;
     изменённый файл получает новое имя (по хэшу), ссылки во всех страницах меняются на него;
  2. загрузчик в страницах (между метками iris-loader) собирается заново из tools/patches/loader.js;
  3. общие файлы, на которые больше никто не ссылается, удаляются.
Повторный запуск ничего не меняет. Запуск из корня репозитория: python3 tools/refresh_code.py"""
import glob, hashlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for sub in ('tools', os.path.join('tools', 'voice'), os.path.join('tools', 'data')):
    sys.path.insert(0, os.path.join(ROOT, sub))
import apply  # noqa: E402

LOADER_START, LOADER_END = '<!--iris-loader:start--><script>', '</script><!--iris-loader:end-->'


def read(p):
    return open(p, encoding='utf8').read()


def write(p, s):
    with open(p, 'w', encoding='utf8') as f:
        f.write(s)


def main():
    pages = [os.path.join(ROOT, 'platform', 'index.html')] + sorted(glob.glob(os.path.join(ROOT, 'platform', 's-*.html')))
    texts = {p: read(p) for p in pages}

    # 1. крючки в общих файлах кода
    refs = sorted({r for s in texts.values() for r in re.findall(r'data-iris-src="(assets/app-[0-9a-f]{12}\.js)"', s)})
    applied, rename = {}, {}
    for ref in refs:
        s = read(os.path.join(ROOT, 'platform', ref))
        out = s
        for h in apply.HOOKS:
            mark, old, new = h[:3]
            want = h[3] if len(h) > 3 else 1
            if mark in out or out.count(old) != want:
                continue
            out = out.replace(old, new)
            applied[mark] = applied.get(mark, 0) + 1
        if out != s:
            name = 'assets/app-' + hashlib.sha256(out.encode()).hexdigest()[:12] + '.js'
            write(os.path.join(ROOT, 'platform', name), out)
            rename[ref] = name
    for h in apply.HOOKS:
        if h[0] in applied and applied[h[0]] != 1:
            raise SystemExit('крючок %s наложен %d раз — ожидали один' % (h[0], applied[h[0]]))
    missing = [h[0] for h in apply.HOOKS if h[0].startswith('/*iris-') and h[0] not in applied
               and not any(h[0] in read(os.path.join(ROOT, 'platform', r)) for r in refs)]
    if missing:
        raise SystemExit('не нашёл, куда наложить: %s' % ', '.join(missing))

    # 2. загрузчик
    slim_new = apply.slim(read(os.path.join(ROOT, 'tools', 'patches', 'loader.js')))
    changed = 0
    for p, s in texts.items():
        for a, b in rename.items():
            s = s.replace('"' + a + '"', '"' + b + '"')
        i, j = s.find(LOADER_START), s.find(LOADER_END)
        if i >= 0 and j > i:
            inline = s[i + len(LOADER_START):j]
            k = inline.find('var INFLATE = (')
            e = inline.find(');\nfunction b64d(', k)
            if k < 0 or e < 0:
                raise SystemExit(os.path.basename(p) + ': не нашёл распаковщик в загрузчике')
            inflate = inline[k + len('var INFLATE = ('):e]
            s = s[:i + len(LOADER_START)] + slim_new.replace('__IRIS_INFLATE__', inflate) + s[j:]
        if s != texts[p]:
            write(p, s)
            changed += 1

    apply.clean_assets()
    print('крючки наложены: %s' % (', '.join(sorted(applied)) or 'нет новых'))
    for a, b in rename.items():
        print('%s -> %s' % (a, b))
    print('страниц обновлено: %d из %d' % (changed, len(pages)))


if __name__ == '__main__':
    main()
