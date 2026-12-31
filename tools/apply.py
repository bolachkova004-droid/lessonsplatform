#!/usr/bin/env python3
"""Слой доработок поверх собранных страниц платформы.

Запуск из корня репозитория:  python3 tools/apply.py [--tts DIR] [--no-audio]
  --tts DIR   папка с kokoro-v1.0.onnx, voices-v1.0.bin и venv/ (python с kokoro-onnx) — дозаписать недостающие фразы
Что делает (повторный запуск ничего не ломает — всё заменяется по меткам):
  1. небольшие «крючки» в основном скрипте (доступ к профилю, один и тот же голос устройства);
  2. данные: транскрипция (ipa-data) и наборы слов для целей (iris-packs);
  3. озвучка: всё, что могут произнести игры и кнопки 🔊, получает запись голосом платформы (без робота);
  4. скрипты и стили из tools/patches/ — в конец каждой страницы.
Страницы: platform/index.html и все лёгкие страницы учеников platform/s-*.html.
Секретов здесь нет и не нужно: ключ преподавателя и ссылки учеников хранятся вне репозитория."""
import argparse, glob, hashlib, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'voice'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'data'))
import harvest, packs as packdata, advent as adventdata, students as studentdata  # noqa: E402

PATCH_ORDER = ['explain.js', 'review.js', 'goal.js', 'ipa.js', 'offline.js', 'advent.js', 'nystickers.js', 'nygames.js', 'birthday.js', 'firwick.js']
CSS_ORDER = ['patch.css', 'advent.css', 'nygames.css', 'birthday.css']
EARLY_ORDER = ['early/box-client.js']          # сразу после библиотеки MQTT, до основного скрипта
EARLY_START, EARLY_END = '<!--iris-early:start-->', '<!--iris-early:end-->'
BOOT_HEAD = ('<!--iris-boot-head:start-->', '<!--iris-boot-head:end-->')  # 🎄 новогодний экран загрузки: стиль и включатель
BOOT_BODY = ('<!--iris-boot-body:start-->', '<!--iris-boot-body:end-->')  # и его разметка — первой в <body>
IN_APP = r"/(Telegram|FBAN|FBAV|Instagram|VKClient|VKAndroidApp|WhatsApp|Line\/|MicroMessenger|OKApp|; wv\))/i"
START, END = '<!--iris-patch:start-->', '<!--iris-patch:end-->'
VOICE = 'bf_emma'
VOICES = {'f': 'bf_emma', 'm': 'bm_george', 'f2': 'bf_isabella', 'm2': 'bm_fable',
          # B1–B2: самые живые голоса Kokoro (и американский акцент — как на экзаменах)
          'f3': 'af_heart', 'f4': 'af_bella', 'm3': 'am_michael', 'm4': 'am_fenrir'}

HOOKS = [
    # доступ к профилю и сохранению для слоя доработок (функции объявлены в том же замыкании)
    ('iris-core-hook', '    function profile() {',
     "    window.__irisCore = { profile: function () { return profile(); }, save: function () { return save(); }, notify: function (m) { return notify(m); }, norm: function (x) { return norm(x); }, state: function () { return state; }, addWord: function (a, b, c, d) { return addWord(a, b, c, d); } }; /*iris-core-hook*/\n    function profile() {"),
    # голос устройства (когда записи нет): всегда один и тот же женский британский голос, как у записей — без скачков «робот ↔ женский»
    ('iris-voice-pin', "            const f = list.find(v => FEMALE.test(v.name)) || list[0], m = list.find(v => MALE.test(v.name) && v !== f) || null;",
     "            let pin = null; /*iris-voice-pin*/\n            try { pin = localStorage.getItem('iris-voice-f'); } catch (_) { }\n            const f = (pin && list.find(v => v.name === pin)) || list.find(v => FEMALE.test(v.name) && /^en[-_]GB/i.test(v.lang)) || list.find(v => FEMALE.test(v.name)) || list[0], m = list.find(v => MALE.test(v.name) && v !== f) || null;\n            try { if (f && !pin && list.length > 1) localStorage.setItem('iris-voice-f', f.name); } catch (_) { }"),
    ('iris-voice-default', "                    const male = /^m/.test(opts.who || ''), v = male ? (vs.m || vs.any) : /^f/.test(opts.who || '') ? (vs.f || vs.any) : vs.any;",
     "                    const male = /^m/.test(opts.who || ''), v = male ? (vs.m || vs.f || vs.any) : (vs.f || vs.any); /*iris-voice-default*/"),
    # цель ученика (скрытое поле iris-goal) не считается письменным ответом в сводке преподавателя
    ('iris-goal-score', "                if (!el.dataset.a) {\n                    sc[3]++;",
     "                if (!el.dataset.a) {\n                    if (el.dataset.field !== 'iris-goal') /*iris-goal-score*/\n                    sc[3]++;"),
    # свой «почтовый ящик» (platform/api/box.php) — первым в списке серверов связи; без ящика на хостинге он просто молчит
    ('iris-box', "        const DEFAULT_BROKERS = [\n",
     "        const DEFAULT_BROKERS = [\n            { url: 'iris-box' }, /*iris-box*/\n"),
    # разрешить странице обращаться к своему сайту (ящик) и запускать офлайн-режим (sw.js)
    ("connect-src 'self'", 'connect-src wss://', "connect-src 'self' wss://"),
    ("worker-src blob: 'self'", 'worker-src blob:;', "worker-src blob: 'self';"),
    # личный код не остаётся в адресной строке (история, скриншоты, пересылка), если вход сохранился в браузере.
    # Во встроенных браузерах мессенджеров код остаётся: оттуда открывают «в Safari», а память у них разная.
    ('iris-url-key', "        function keepInUrl(token, hash) { try {\n            const u = new URL(location.href);\n            u.searchParams.set('k', token);",
     "        function keepInUrl(token, hash) { try {\n            const u = new URL(location.href);\n            let kept = false; /*iris-url-key*/\n            try { kept = (JSON.parse(localStorage.getItem('iris-access-v1') || 'null') || {}).t === token; } catch (_) { }\n            if (kept && !" + IN_APP + ".test(navigator.userAgent)) u.searchParams.delete('k'); else u.searchParams.set('k', token);"),
    # после обрыва связи — дослать ответы открытого урока
    ('iris-resync', "        function scheduleSync() {",
     "        window.__irisResync = () => { try { scheduleSync(); } catch (_) { } }; /*iris-resync*/\n        function scheduleSync() {"),
    # общий код и стили — отдельными файлами с этого же сайта (assets/app-*.js|css)
    ("script-src 'self'", "script-src 'unsafe-inline';", "script-src 'self' 'unsafe-inline';"),
    ("style-src 'self'", "style-src 'unsafe-inline';", "style-src 'self' 'unsafe-inline';"),
    # пока загрузчик открывает уроки и качает общий код, сообщение «платформа не запустилась» не показываем
    ('window.__irisReady || window.__irisBooting)', "if (window.__irisReady)", "if (window.__irisReady || window.__irisBooting)"),
    # безопасность (проверка #87): роль преподавателя — только по ссылке преподавателя, а не из адреса страницы
    ('/*iris-teacher-role*/', "join(lesson || '', room || '', key || '', t === 't' ? 'teacher' : 'student')",
     "join(lesson || '', room || '', key || '', t === 't' && accessInfo && accessInfo.role === 'teacher' ? 'teacher' : 'student') /*iris-teacher-role*/"),
    # безопасность (проверка #87): ответы от имени ученика без его подписи не принимаются
    ('/*iris-signed-answers*/', "if (entry && typeof sub.m === 'string' && teacherSecret && sub.m !== await studentMac(await studentToken(teacherSecret, entry.id), sub.e + '|' + sub.l + '|' + sub.t))",
     "if (entry && (typeof sub.m !== 'string' || !teacherSecret || sub.m !== await studentMac(await studentToken(teacherSecret, entry.id), sub.e + '|' + sub.l + '|' + sub.t))) /*iris-signed-answers*/"),
    ('Онлайн-перевод сейчас не отвечает', "'Перевод онлайн сейчас недоступен.'",
     "'Онлайн-перевод сейчас не отвечает. Впишите перевод сами — слово всё равно сохранится в словаре.'", 3),
]


def apply_hooks(s, path):
    for h in HOOKS:
        mark, old, new = h[:3]
        want = h[3] if len(h) > 3 else 1
        if mark in s:
            continue
        n = s.count(old)
        if n != want:
            raise SystemExit('%s: крючок %s — найдено %d вхождений вместо %d' % (path, mark, n, want))
        s = s.replace(old, new)
    return s


def inject_lessons(s, lessons, vocab, extra_owners=()):
    """Новые уроки из tools/lessons: запись в списке уроков + панель (повторный запуск заменяет их).
    extra_owners — новые ученики (tools/data/students.py), у которых в странице ещё может не быть уроков."""
    import seal as sealer
    data = read_json(s, 'platform-data')
    owners = {d['owner'] for d in data} | set(extra_owners) | set(re.findall(r'<!--iris-owner:([a-z0-9-]+)-->', s))
    mine = [(d, h) for d, h in lessons if d['owner'] in owners]
    if not mine:
        return s
    ids = {d['id'] for d, _ in mine}
    for pid, a, b in sorted(sealer._panes(s, ids), key=lambda x: -x[1]):
        s = s[:a] + s[b:]
    data = [d for d in data if d['id'] not in ids]
    new = {x['id']: x for x in studentdata.NEW}
    for d, h in mine:
        base = next((x for x in data if x['owner'] == d['owner']), None)
        if base:
            full = {k: base[k] for k in ('name', 'greeting', 'initials') if k in base}
        else:
            st = new.get(d['owner'], {})
            full = {'name': st.get('name', d['owner']), 'greeting': st.get('greeting', st.get('name', d['owner'])), 'initials': st.get('initials', d['owner'][:1].upper())}
        full.update(d)
        prev = [x for x in data if x['owner'] == d['owner']]
        pos = sealer._panes(s, {prev[-1]['id']}) if prev else []
        at = pos[0][2] if pos else s.find('<div id="lesson-panels">') + len('<div id="lesson-panels">')
        s = s[:at] + '\n' + h + s[at:]
        if prev:
            data.insert(data.index(prev[-1]) + 1, full)
        else:
            data.append(full)
    m = json_block(s, 'platform-data')
    s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + s[m.end(2):]
    v = read_json(s, 'vocabulary-data')
    if isinstance(v, dict) and vocab:
        for k, x in vocab.items():
            v.setdefault(k, x)
        s = write_manifest(s, 'vocabulary-data', v)
    return s


def ensure_students(pages, index_path, secret):
    """Новые ученики: запись доступа, пункт в списке, переход с главной на личную страницу и сама страница."""
    import hashlib as hl, hmac as hm
    import seal as sealer
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    s = pages[index_path]
    acc = read_json(s, 'access-data')
    tpl = next(p for p in pages if os.path.basename(p).startswith('s-'))
    created = []
    for st in studentdata.NEW:
        tok = sealer.student_token(secret, st['id'])
        if not any(e.get('id') == st['id'] for e in acc['entries']):
            raw = hm.new(secret.encode(), ('iris-class:' + st['profile']).encode(), hl.sha256).digest()
            iv = os.urandom(12)
            c = sealer.b64e(iv + AESGCM(hl.sha256(('iris-class-wrap:' + tok).encode()).digest()).encrypt(iv, raw, None))
            acc['entries'].append({'id': st['id'], 'profile': st['profile'], 'name': st['name'],
                                   'v': sealer.b64e(hl.sha256(('iris-entry:' + tok).encode()).digest()), 'c': c})
        pid = hl.sha256(('iris-page:' + tok).encode()).hexdigest()[:20]
        m = re.search(r'var P = \[([^\]]*)\]', s)
        if m and pid not in m.group(1):
            s = s[:m.end(1)] + ', "%s"' % pid + s[m.end(1):]
        if '<option value="%s">' % st['profile'] not in s:
            m = re.search(r'(<select id="profile-select"[^>]*>.*?)(</select>)', s, re.S)
            s = s[:m.end(1)] + '<option value="%s">%s</option>' % (st['profile'], st['name']) + s[m.end(1):]
        page = os.path.join(ROOT, 'platform', 's-%s.html' % pid)
        if page not in pages:
            t = pages[tpl]
            old = re.search(r"if \(hx\(b\) !== '([0-9a-f]{20})'\)", t).group(1)
            t = t.replace("if (hx(b) !== '%s')" % old, "if (hx(b) !== '%s')" % pid)
            ids = {d['id'] for d in read_json(t, 'platform-data')}
            for _, a, b in sorted(sealer._panes(t, ids), key=lambda x: -x[1]):
                t = t[:a] + t[b:]
            t = set_json(t, 'platform-data', [])
            mm = re.search(r'(<select id="profile-select"[^>]*>)(.*?)(</select>)', s, re.S)
            t = re.sub(r'(<select id="profile-select"[^>]*>)(.*?)(</select>)', lambda x: x.group(1) + mm.group(2) + x.group(3), t, count=1, flags=re.S)
            t = t.replace('<body>', '<body>\n<!--iris-owner:%s-->' % st['profile'], 1)
            la = read_json(t, 'access-data')  # лёгкая версия (без хранилища преподавателя); light_privacy оставит только свою запись
            la['entries'] = [x for x in acc['entries'] if x.get('profile') == st['profile']]
            t = write_manifest(t, 'access-data', la)
            pages[page] = t
            created.append(os.path.relpath(page, ROOT))
    s = write_manifest(s, 'access-data', acc)
    pages[index_path] = s
    return created


def load_lessons():
    """tools/lessons/l_*.py → build() → [(meta, pane_html)], {слово: перевод}"""
    import importlib.util
    out, vocab = [], {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'tools', 'lessons', 'l_*.py'))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for meta, pane, voc in mod.build():
            out.append((meta, pane))
            vocab.update(voc)
    return out, vocab


def load_fixes():
    """tools/lessons/g_*.py → build_fixes() → {id раздела: (где, html)} — замена объяснений в готовых уроках."""
    import importlib.util
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'tools', 'lessons', 'g_*.py'))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out.update(mod.build_fixes())
    return out


def _div_end(s, a):
    """Конец <div …>, открытого в позиции a (по глубине вложенности)."""
    depth = 0
    for t in re.finditer(r'<div\b|</div>', s[a:]):
        depth += 1 if t.group(0) == '<div' else -1
        if depth == 0:
            return a + t.end()
    raise SystemExit('div не закрыт')


def apply_fixes(s, fixes):
    """Заменяет таблицу Grammar Bank (или указанный кусок) в разделе урока. Вставка между метками
    <!--iris-g:id--> … <!--/iris-g-->, поэтому повторный запуск заменяет её же."""
    done = []
    for sid, (where, block) in fixes.items():
        m = re.search(r'<section class="step" id="%s"[^>]*>' % re.escape(sid), s)
        if not m:
            continue
        a, b = m.end(), s.find('</section>', m.end())
        body = s[a:b]
        tag, end = '<!--iris-g:%s-->' % sid, '<!--/iris-g-->'
        new = tag + block + end
        i = body.find(tag)
        if i >= 0:
            j = body.find(end, i) + len(end)
            body = body[:i] + new + body[j:]
        elif where == 'bank':
            i = body.find('<div class="bank bank-grammar">')
            if i < 0:
                raise SystemExit('%s: нет Grammar Bank' % sid)
            j = _div_end(body, i)
            inner = body[i + len('<div class="bank bank-grammar">'):j - len('</div>')]
            # всё, что в таблице после правила (упражнения, карточки), остаётся на месте
            cut = [k for k in (inner.find('<div class="ex"'), inner.find('<p class="rubric"'), inner.find('<div class="deck')) if k >= 0]
            rest = inner[min(cut):] if cut else ''
            body = body[:i] + new + rest + body[j:]
        else:
            _, start, stop = where
            i, j = body.find(start), body.find(stop)
            if i < 0 or j < i:
                raise SystemExit('%s: не нашёл место для замены' % sid)
            body = body[:i] + new + body[j:]
        body = re.sub(r'Read the (?:rules? in the )?(?:<b>)?Grammar Bank(?:</b>)?(?: [0-9A-Z]{2}\b)?', 'Read the steps', body)
        body = body.replace('Прочитайте Grammar Bank', 'Прочитайте шаги')
        body = re.sub(r'More exercises: Grammar Bank [0-9A-Z]{2} →', 'More exercises →', body)
        s = s[:a] + body + s[b:]
        done.append(sid)
    return s, done


AMERICAN = {'f': 'f3', 'm': 'm3', 'f2': 'f4', 'm2': 'm4'}


def american(s):
    """В data-lines аудирований заменить голоса на американские (af_heart, am_michael, af_bella, am_fenrir)."""
    import html as H

    def sub(m):
        lines = json.loads(H.unescape(m.group(1)))
        who = [w for w, _ in lines]
        used = set(who)
        # если в диалоге есть и f, и f3 — это два разных человека: не склеивать их в один голос
        swap = {w: n for w, n in AMERICAN.items() if w in used and n not in used}
        return 'data-lines="%s"' % H.escape(json.dumps([[swap.get(w, w), t] for w, t in lines], ensure_ascii=False), quote=True)
    return re.sub(r'data-lines="([^"]*)"', sub, s)


def light_privacy(s):
    """Личная страница ученика: только его запись доступа и его имя в меню (аудит, п. 5)."""
    owners = {d.get('owner') for d in read_json(s, 'platform-data')}
    m = json_block(s, 'access-data')
    a = json.loads(m.group(2))
    a['entries'] = [e for e in a['entries'] if e.get('profile') in owners]
    s = s[:m.start(2)] + json.dumps(a, ensure_ascii=False).replace('</', '<\\/') + s[m.end(2):]
    def opts(mm):
        keep = ''.join(o for o in re.findall(r'<option value="[^"]*">[^<]*</option>', mm.group(2)) if re.search(r'value="([^"]*)"', o).group(1) in owners)
        return mm.group(1) + keep + mm.group(3)
    s = re.sub(r'(<select id="profile-select"[^>]*>)(.*?)(</select>)', opts, s, count=1, flags=re.S)
    return s


def light_audio(s):
    """Личная страница: в списке записей — только фразы, которые есть на этой странице (аудит, п. 4)."""
    import html as H
    hay = H.unescape(re.sub(r'<script type="application/json" id="audio-(data|dur)">.*?</script>', '', s, flags=re.S))
    hay2 = hay.replace('\\u2019', '’').replace('\\"', '"')
    audio, dur = read_json(s, 'audio-data'), read_json(s, 'audio-dur')
    keep, said = {}, {t for _, t in harvest.harvest(s)}
    for k, v in audio.items():
        t = k.split('|', 1)[1]
        if t in said or t in hay2 or json.dumps(t, ensure_ascii=False)[1:-1] in hay:
            keep[k] = v
    files = set(keep.values())
    s = write_manifest(s, 'audio-data', keep)
    if json_block(s, 'audio-dur'):
        s = write_manifest(s, 'audio-dur', {k: v for k, v in dur.items() if k in files})
    return s, len(audio) - len(keep)


def json_block(s, tag):
    m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag, s, re.S)
    return m


def set_json(s, tag, obj):
    text = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    m = json_block(s, tag)
    block = '<script type="application/json" id="%s">%s</script>' % (tag, text)
    if m:
        return s[:m.start()] + block + s[m.end():]
    i = s.rfind('</body>')
    return s[:i] + block + '\n' + s[i:]


def read_json(s, tag):
    m = json_block(s, tag)
    return json.loads(m.group(2)) if m else {}


def write_manifest(s, tag, obj):
    # манифест записей пишем в том же виде, что и сборка
    m = json_block(s, tag)
    text = json.dumps(obj, ensure_ascii=False).replace('</', '<\\/')
    return s[:m.start(2)] + text + s[m.end(2):]


def pack_payload():
    P = packdata.parse()
    return {'goals': packdata.GOALS, 'areas': {k: list(v) for k, v in packdata.AREAS.items()}, 'packs': P}


def ipa_words(pages, payload):
    words = set()
    add = lambda t: words.update(w for w in re.findall(r"[a-z][a-z'-]*", t.lower().replace('’', "'")))
    for s in pages.values():
        for k in read_json(s, 'core-dict'):
            add(k)
        for m in re.finditer(r'<div class="flip-front">([^<]{1,80})</div>', s):
            add(m.group(1))
        try:
            voc = read_json(s, 'vocabulary-data')
            for k in (voc if isinstance(voc, dict) else {}):
                add(k)
        except Exception:
            pass
    for rows in payload['packs'].values():
        for w in rows:
            add(w['en'])
    return words


def build_ipa(words, cache, path):
    import ipa
    have = {}
    if os.path.exists(path):
        have = json.load(open(path, encoding='utf8'))
    todo = {w for w in words if w not in have and len(w) > 0}
    if todo:
        try:
            have.update(ipa.build(sorted(todo | set(have)), cache))
            for w in todo:
                have.setdefault(w, '')
        except Exception as e:  # нет сети — оставляем то, что есть
            print('  транскрипция: не обновлена (%s)' % e)
    have = {k: v for k, v in sorted(have.items())}
    json.dump(have, open(path, 'w', encoding='utf8'), ensure_ascii=False, indent=0, sort_keys=True)
    return {k: v for k, v in have.items() if v}


def old_inset(css):
    """inset: … → top/right/bottom/left: старые iPad и iPhone (iOS до 14.5) не знают inset, и окна (календарь, цель) открывались размером 0."""
    def rep(m):
        v = m.group(2).split()
        if not 1 <= len(v) <= 4 or 'var(' in m.group(2):
            return m.group(0)
        t, r, b, l = (v * 4)[:1] + [v[1 % len(v)]] + [v[2 % len(v)] if len(v) > 2 else v[0]] + [v[3] if len(v) == 4 else v[1 % len(v)]]
        return '%stop:%s;right:%s;bottom:%s;left:%s' % (m.group(1), t, r, b, l)
    return re.sub(r'([{;]\s*)inset:([^;}]+)', rep, css)


def slim(js):
    # без комментариев в начале строк и отступов — страница легче (многострочных шаблонных строк в доработках нет)
    js = re.sub(r'^\s*/\*.*?\*/\s*', '', js, count=1, flags=re.S)
    out = []
    for line in js.split('\n'):
        t = line.strip()
        if not t or t.startswith('//'):
            continue
        out.append(t)
    return '\n'.join(out)


def clip_name(text, who='f'):
    return 'audio/' + hashlib.sha1((VOICES.get(who, VOICE) + '|' + text).encode()).hexdigest()[:16] + '.mp3'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tts', help='папка Kokoro (модель и venv) для дозаписи фраз')
    ap.add_argument('--no-audio', action='store_true')
    ap.add_argument('--cache', default=os.path.join(ROOT, '.cache'))
    ap.add_argument('--secret-file', help='файл с кодом преподавателя (вне репозитория); или переменная IRIS_SECRET')
    ap.add_argument('--no-seal', action='store_true', help='не шифровать уроки (только для отладки)')
    args = ap.parse_args()
    import seal as sealer
    secret = os.environ.get('IRIS_SECRET') or (open(args.secret_file).read().strip() if args.secret_file else '')
    paths = [os.path.join(ROOT, 'platform', 'index.html')] + sorted(glob.glob(os.path.join(ROOT, 'platform', 's-*.html')))
    pages = {p: open(p, encoding='utf8').read() for p in paths}
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'lessons'))
    lessons, lesson_vocab = load_lessons()
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import revision
    for p, s in pages.items():
        if 'iris-sealed' in s or 'data-iris-src' in s:
            if not secret:
                raise SystemExit('страницы зашифрованы: нужен код преподавателя (IRIS_SECRET или --secret-file)')
            pages[p] = sealer.unseal(s, secret)
    if not secret and not args.no_seal:
        raise SystemExit('нужен код преподавателя (IRIS_SECRET или --secret-file), чтобы зашифровать уроки; для отладки — --no-seal')
    fixes = load_fixes()
    for p in ensure_students(pages, paths[0], secret):
        print('новый ученик: создана страница', p)
    paths = [paths[0]] + sorted(p for p in pages if p != paths[0])
    for p in pages:
        pages[p] = inject_lessons(pages[p], lessons, lesson_vocab, [x['id'] for x in studentdata.NEW] if p == paths[0] else ())
        pages[p], done = apply_fixes(pages[p], fixes)
        pages[p], nrev = revision.add(pages[p])  # 🔁 повторение пройденного — первым этапом каждого урока
        if nrev and p == paths[0]:
            print('повторение добавлено в уроков:', nrev)
        if done:
            print('%-40s объяснений грамматики обновлено: %d' % (os.path.relpath(p, ROOT), len(done)))
    m = re.search(r'const irisInflate = (\(\(\) => \{.*?\}\)\(\));\n\s*window\.irisInflate', pages[paths[0]], re.S)
    if not m:
        raise SystemExit('не нашёл распаковщик irisInflate')
    loader = slim(open(os.path.join(ROOT, 'tools', 'patches', 'loader.js'), encoding='utf8').read()).replace('__IRIS_INFLATE__', m.group(1))
    payload = pack_payload()
    pack_texts = sorted({norm for rows in payload['packs'].values() for w in rows for norm in (harvest.norm(w['en']), harvest.norm(w['ex']))}
                        | {harvest.norm(t) for t in adventdata.texts()})
    advent = adventdata.payload()
    gpath = os.path.join(ROOT, 'tools', 'data', 'greetings.json')  # 🎂 личные поздравления, зашифрованы ключом ученика (tools/patches/birthday.js)
    greet = json.load(open(gpath)) if os.path.exists(gpath) else {'v': 1, 'g': {}}

    # --- диалоги на слух — только живыми американскими голосами (просьба преподавателя, декабрь 2026) ---
    for p in pages:
        pages[p] = american(pages[p])

    # --- озвучка ---
    need = {}
    for p, s in pages.items():
        audio, dw = read_json(s, 'audio-data'), set(read_json(s, 'core-dict'))
        items = harvest.harvest(s) + [('f', t) for t in pack_texts]
        miss = sorted({(w if w in VOICES else 'f', t) for w, t in items if not harvest.covered(t, w, audio, dw)})
        need[p] = miss
    union = sorted({x for v in need.values() for x in v})
    audio_dir = os.path.join(ROOT, 'platform', 'audio')
    todo = [x for x in union if not os.path.exists(os.path.join(ROOT, 'platform', clip_name(x[1], x[0])))]
    durs = {}
    if todo and args.tts and not args.no_audio:
        py = os.path.join(args.tts, 'venv', 'bin', 'python')
        print('озвучка: записываю %d фраз…' % len(todo))
        r = subprocess.run([py, os.path.join(ROOT, 'tools', 'voice', 'render.py'), args.tts, audio_dir], input=json.dumps([[VOICES[w], t] for w, t in todo]), capture_output=True, text=True)
        if r.returncode:
            sys.stderr.write(r.stderr)
            raise SystemExit('озвучка: ошибка')
        durs.update(json.loads(r.stdout or '{}'))
    elif todo:
        print('озвучка: нет записей для %d фраз (запустите с --tts, чтобы дозаписать)' % len(todo))

    words = ipa_words(pages, payload)
    ipa_table = build_ipa(words, args.cache, os.path.join(ROOT, 'tools', 'data', 'ipa.json'))

    js = '\n'.join(slim(open(os.path.join(ROOT, 'tools', 'patches', f), encoding='utf8').read()) for f in PATCH_ORDER)
    css = old_inset('\n'.join(open(os.path.join(ROOT, 'tools', 'patches', f), encoding='utf8').read() for f in CSS_ORDER))
    if '</script' in js.lower() or '</style' in css.lower():
        raise SystemExit('в доработках не должно быть </script> и </style>')

    early = '\n'.join(slim(open(os.path.join(ROOT, 'tools', 'patches', f), encoding='utf8').read()) for f in EARLY_ORDER)
    boot_ny = json.dumps({'on': adventdata.ON, 'from': adventdata.NY_FROM, 'to': adventdata.NY_TO})
    boot_js = slim(open(os.path.join(ROOT, 'tools', 'patches', 'boot.js'), encoding='utf8').read()).replace('__IRIS_NY__', boot_ny)
    boot_css = open(os.path.join(ROOT, 'tools', 'patches', 'boot.css'), encoding='utf8').read()
    boot_html = open(os.path.join(ROOT, 'tools', 'patches', 'boot.html'), encoding='utf8').read().strip()
    for p, s in pages.items():
        s = apply_hooks(s, p)
        # ранние доработки — сразу после библиотеки MQTT
        a, b = s.find(EARLY_START), s.find(EARLY_END)
        if a >= 0 and b > a:
            s = s[:a] + s[b + len(EARLY_END):]
        i = s.find('<script>/* MQTT.js')
        j = s.find('</script>', i) + len('</script>')
        if i < 0:
            raise SystemExit(p + ': нет библиотеки MQTT')
        s = s[:j] + '\n' + EARLY_START + '<script>' + early + '</script>' + EARLY_END + s[j:]
        # новогодний экран загрузки: стиль и включатель — в <head>, разметка — первой в <body>
        for x, y in (BOOT_HEAD, BOOT_BODY):
            a, b = s.find(x), s.find(y)
            if a >= 0 and b > a:
                s = s[:a] + s[b + len(y):]
        h, i = s.find('</head>'), s.find('<body>')
        if h < 0 or i < h:
            raise SystemExit(p + ': нет </head> или <body>')
        s = (s[:h] + BOOT_HEAD[0] + '<style id="iris-boot-css">' + boot_css + '</style><script>' + boot_js + '</script>' + BOOT_HEAD[1]
             + s[h:i + 6] + BOOT_BODY[0] + boot_html + BOOT_BODY[1] + s[i + 6:])
        # манифест записей
        audio, dur = read_json(s, 'audio-data'), read_json(s, 'audio-dur')
        added = 0
        for who, t in need[p]:
            name = clip_name(t, who)
            if os.path.exists(os.path.join(ROOT, 'platform', name)):
                audio[who + '|' + t] = name
                if name in durs:
                    dur[name] = durs[name]
                elif name not in dur:
                    try:
                        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(ROOT, 'platform', name)], capture_output=True, text=True).stdout.strip()
                        dur[name] = round(float(out), 2)
                    except Exception:
                        pass
                added += 1
        s = write_manifest(s, 'audio-data', audio)
        if json_block(s, 'audio-dur'):
            s = write_manifest(s, 'audio-dur', dur)
        # данные и доработки
        a, b = s.find(START), s.find(END)
        if a >= 0 and b > a:
            s = s[:a] + s[b + len(END):]
        for tag in ('ipa-data', 'iris-packs', 'iris-advent', 'iris-greet'):
            m = json_block(s, tag)
            if m:
                s = s[:m.start()] + s[m.end():]
        block = (START + '\n<script type="application/json" id="ipa-data">' + json.dumps(ipa_table, ensure_ascii=False, separators=(',', ':')) + '</script>\n'
                 + '<script type="application/json" id="iris-packs">' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>\n'
                 + '<script type="application/json" id="iris-advent">' + json.dumps(advent, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>\n'
                 + '<script type="application/json" id="iris-greet">' + json.dumps(greet, separators=(',', ':')) + '</script>\n'
                 + '<style id="iris-patch-css">' + css + '</style>\n<script id="iris-patch-js">' + js + '</script>\n' + END + '\n')
        i = s.rfind('</body>')
        if i < 0:
            raise SystemExit(p + ': нет </body>')
        s = s[:i] + block + s[i:]
        trimmed = 0
        if os.path.basename(p).startswith('s-'):
            s = light_privacy(s)
            s, trimmed = light_audio(s)
        if not args.no_seal:
            s = sealer.seal(s, secret, loader)
        open(p, 'w', encoding='utf8').write(s)
        print('%-40s записей добавлено: %3d  без записи: %d  лишних убрано: %d  размер: %d КБ' % (os.path.relpath(p, ROOT), added, len(need[p]) - added, trimmed, len(s.encode()) // 1024))


def clean_assets():
    # общие файлы, на которые больше не ссылается ни одна страница, — удалить
    d = os.path.join(ROOT, 'platform', 'assets')
    if not os.path.isdir(d):
        return
    used = set()
    for p in glob.glob(os.path.join(ROOT, 'platform', '*.html')):
        used.update(re.findall(r'assets/(app-[0-9a-f]{12}\.(?:json|css|js))\b', open(p, encoding='utf8').read()))
    for f in os.listdir(d):
        if re.fullmatch(r'app-[0-9a-f]{12}\.(js|css|json)', f) and f not in used:
            os.remove(os.path.join(d, f))


if __name__ == '__main__':
    main()
    clean_assets()
