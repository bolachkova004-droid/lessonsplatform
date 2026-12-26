"""🔁 Revision в каждом уроке: вспоминание пройденного в начале и возвращение к нему по ходу урока.

Собирается при сборке (apply.py) из прошлых уроков самого ученика. Принципы:
  • сначала вспомнить по памяти, потом проверить (слова — вписать самому, без вариантов);
  • разная давность: прошлый урок (больше всего), позапрошлый и один более ранний;
  • старое используется в новом: после аудирования / чтения, в грамматике (сравнить две конструкции),
    в говорении, в конце урока (по памяти) и через 2–3 дня дома.
Повторный запуск заменяет всё добавленное. Первый урок ученика и домашки не трогаются; урок с norev=True тоже."""
import html, json, random, re

from kit import _ex, rubric, gap, picker, phrases, img
from wordpics import PICS

START, END = '<!--rvx-start-->', '<!--rvx-end-->'

LABEL = 'Revision'
GRAMMAR_LABELS = {'Grammar', 'Grammar Bank', 'Homework: grammar', 'Practice', 'Accuracy', 'Language focus', 'Teach', 'Test again', 'Homework: rule', 'Grammar practice'}


def _read(s, tag):
    m = re.search(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag, s, re.S)
    return m, (json.loads(m.group(2)) if m else None)


def _pane(s, lid):
    import seal
    p = seal._panes(s, {lid})
    return (p[0][1], p[0][2]) if p else None


def _sections(pane_html):
    return re.findall(r'<section class="step" id="([^"]+)" data-label="([^"]*)">(.*?)</section>', pane_html, re.S)


def _words(pane_html):
    out = []
    for front, back in re.findall(r'<div class="flip-front">(?:<img[^>]*>)?\s*([^<]+?)\s*</div><div class="flip-back">(.*?)</div>', pane_html, re.S):
        m = re.search(r'<span class="ru-line">([^<]+)</span>', back)
        if m:
            w, r = html.unescape(front.strip()), html.unescape(m.group(1).strip())
            if 1 <= len(w) <= 40 and r:
                out.append((w, r))
    return out


def _items(pane_html):
    """Пункты упражнений из грамматических разделов: ровно один пропуск с ответом, без «собери из слов»."""
    pref, other = [], []
    for sid, label, body in _sections(pane_html):
        if sid.endswith('-revision'):
            continue
        for ex in re.findall(r'<div class="ex">\s*<ol class="items">(.*?)</ol>', body, re.S):
            for li in re.findall(r'<li>(.*?)</li>', ex, re.S):
                gaps = re.findall(r'class="gap[^"]*"[^>]*data-a="', li)
                if len(gaps) != 1 or 'order-words' in li or 'gap line' in li or '<li' in li or len(li) > 900:
                    continue
                (pref if (label in GRAMMAR_LABELS or 'grammar' in sid) else other).append(li.strip())
    return pref, other


def _renumber(li, prefix, n):
    def sub(m):
        n[0] += 1
        return 'id="%s-%d"' % (prefix, n[0])
    return re.sub(r'id="[^"]+"', sub, li)


def _short(g):
    g = re.sub(r'\s*\(Grammar Easy\)', '', str(g or ''))
    g = re.split(r' · |; ', g)[0].strip()
    return g if len(g) <= 80 else g[:80].rsplit(' ', 1)[0] + '…'


def _box(title, en, ru, extra=''):
    return ('%s<div class="box think talk"><b>↻ %s</b><p>%s</p><span class="ru-line">%s</span>%s</div>%s\n'
            % (START, title, en, ru, extra, END))


def _field(fid, placeholder):
    return '<input class="gap line" id="%s" placeholder="%s">' % (fid, html.escape(placeholder))


def _recall(lid, n, word, ru):
    """Картинка + перевод → вписать слово по памяти (первая буква — подсказка)."""
    core = re.sub(r'^(to|a|an|the) ', '', word)
    head = word[:len(word) - len(core)]
    n[0] += 1
    answers = [word] + ([core] if head else [])
    return '%s %s → %s<i>(%s…)</i> %s' % (img(PICS.get(word, ''), 'pic-inline'), html.escape(ru), '', html.escape(head + core[0]),
                                       gap('rvg-%s-%d' % (lid, n[0]), answers, 16))


def _recycle(pane, lid, words, grammar_old, grammar_new):
    """Возвращения к старому внутри урока. words — слова прошлых уроков, ещё не спрошенные в начале."""
    secs = [(sid, label) for sid, label, _ in _sections(pane) if not sid.endswith('-revision')]

    def pick(*labels):
        for want in labels:
            for sid, label in secs:
                if label == want:
                    return sid
        return None

    def put(sid, block):
        nonlocal pane
        if not sid:
            return
        a = pane.find('<section class="step" id="%s"' % sid)
        b = pane.find('</section>', a)
        if a >= 0 and b > a:
            pane = pane[:b] + block + pane[b:]

    chips = lambda ws: phrases(ws) if ws else ''
    w1, w2 = words[:3], words[3:6] or words[:3]
    if w1:
        put(pick('Listening', 'Reading'), _box('Old words, new text',
            'Close the text. Say what happened in three sentences. Use at least one of these words from past lessons.',
            'Закройте текст и перескажите в трёх предложениях. Используйте хотя бы одно слово из прошлых уроков.', chips(w1)))
    if grammar_old and grammar_new and grammar_old != grammar_new:
        put(pick('Grammar', 'Grammar Bank', 'Language focus'), _box('Then and now',
            'Last time: <b>%s</b>. Today: <b>%s</b>. Say one sentence with each about the same situation. How does the meaning change?'
            % (html.escape(grammar_old), html.escape(grammar_new)),
            'Одна ситуация — две фразы: с прошлой грамматикой и с сегодняшней. Чем отличается смысл?',
            _field('rvx-%s-then' % lid, 'Then…') + _field('rvx-%s-now' % lid, 'Now…')))
    if w2:
        extra = chips(w2)
        put(pick('Speaking', 'Discussion', 'Pair task'), _box('Bring it back',
            'While you speak, use two of these words%s. Your teacher ticks each one.' % (' and one sentence with <b>%s</b>' % html.escape(grammar_old) if grammar_old else ''),
            'Пока говорите, вставьте два слова из прошлых уроков%s. Преподаватель отмечает.' % (' и одну фразу с прошлой грамматикой' if grammar_old else ''), extra))
    put(pick('Review', 'Reflection', 'Feedback', 'Homework'), _box('Before you go',
        'Don’t look back. Write two new words from today, one older word and one sentence with today’s grammar. Then check.',
        'Не подглядывая: два новых слова, одно старое и фраза с сегодняшней грамматикой. Потом проверьте.',
        _field('rvx-%s-exit1' % lid, 'New words…') + _field('rvx-%s-exit2' % lid, 'An older word…') + _field('rvx-%s-exit3' % lid, 'My sentence…')))
    hw = pick('Homework')
    if hw:
        put(hw, _box('In 2–3 days',
            'Without opening the lesson, write three sentences with today’s new words. Then check the cards.',
            'Через 2–3 дня, не открывая урок: три предложения с новыми словами. Потом проверьте по карточкам.',
            _field('rvx-%s-later' % lid, 'Three sentences…')))
    return pane


def strip(s):
    """Убрать прежние разделы повторения (страница, список уроков)."""
    s = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', s, flags=re.S)
    s = re.sub(r'<section class="step" id="[^"]+-revision" data-label="%s">.*?</section>\s*' % LABEL, '', s, flags=re.S)
    s = re.sub(r'<a href="#[^"]+-revision">%s</a>' % LABEL, '', s)
    m, data = _read(s, 'platform-data')
    if data:
        for d in data:
            if d.get('sections'):
                d['sections'] = [x for x in d['sections'] if not (x.get('label') == LABEL and x.get('id', '').endswith('-revision'))]
        s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + s[m.end(2):]
    return s


def add(s):
    s = strip(s)
    m, data = _read(s, 'platform-data')
    if not data:
        return s, 0
    lessons = [d for d in data if d.get('kind') != 'homework' and not d.get('daily')]
    by_owner = {}
    for i, d in enumerate(lessons):
        by_owner.setdefault(d['owner'], []).append((d.get('date') or '0000', i, d))
    added = 0
    for owner, rows in by_owner.items():
        rows.sort(key=lambda x: (x[0], x[1]))
        cache = {}
        for k, (_, _, d) in enumerate(rows):
            prev = [r[2] for r in rows[:k]]
            if not prev or d.get('norev'):
                continue
            rnd = random.Random('iris-revision:' + d['id'])
            src = prev[-2:][::-1] + ([rnd.choice(prev[:-2])] if len(prev) > 2 else [])
            words, items, titles, spare = [], [], [], []
            for j, p in enumerate(src):
                if p['id'] not in cache:
                    pos = _pane(s, p['id'])
                    cache[p['id']] = (_words(s[pos[0]:pos[1]]), _items(s[pos[0]:pos[1]])) if pos else ([], ([], []))
                w, (pref, other) = cache[p['id']]
                titles.append(p.get('title', ''))
                mixed = rnd.sample(w, len(w))
                take = (3, 2, 2)[j]
                words += mixed[:take]
                spare += mixed[take:take + 2]
                pool = pref or other
                items += rnd.sample(pool, min(len(pool), 2 if j == 0 else 1))
            if not words and not items:
                continue
            lid, sid = d['id'], d['id'] + '-revision'
            n = [0]
            body = ('<div class="box hw-intro">🔁 <b>Revision · Повторяем пройденное.</b> Before the new topic — a quick review of «%s».'
                    '<span class="ru-line">Перед новой темой — быстро повторим прошлые уроки. Если что-то забылось, это нормально: для этого и повторяем!</span></div>'
                    % '», «'.join(html.escape(t) for t in titles if t))
            letter = iter('abcd')
            if words:
                body += rubric(next(letter), 'Remember the words. Write them without looking back.', 'Вспомните слова и впишите сами, не подглядывая в прошлые уроки.') + _ex(
                    [_recall(lid, n, w, r) for w, r in rnd.sample(words, len(words))])
            if items:
                body += rubric(next(letter), 'Grammar from past lessons: do you still remember?', 'Грамматика прошлых уроков: помните?') + _ex([_renumber(li, 'rv-' + lid, n) for li in items[:4]])
            prompts = ['Name three words from «%s».' % titles[0], 'What happened in «%s»? Tell me in two sentences.' % titles[0]]
            for p in src[:2]:
                g = _short(p.get('grammar'))
                if g:
                    prompts.append('Make your own sentence: %s.' % g)
            body += rubric(next(letter), 'Say it! Answer your teacher.', 'Скажите вслух: ответьте преподавателю.') + picker(prompts) + phrases(['I remember…', "I've forgotten…", 'Last time we learned…'])
            sec = ('<section class="step" id="%s" data-label="%s">\n    <div class="step-head"><h2>revision: last lessons</h2><span class="mins">8 min</span></div>\n    %s\n</section>\n'
                   % (sid, LABEL, body))
            pos = _pane(s, lid)
            if not pos:
                continue
            pane = s[pos[0]:pos[1]]
            i = pane.find('<main>')
            if i < 0:
                continue
            grammar_old = _short(src[0].get('grammar') or (src[0].get('gvp') or {}).get('g'))
            grammar_new = _short(d.get('grammar') or (d.get('gvp') or {}).get('g'))
            asked = {w for w, _ in words}
            extra = [w for w, _ in spare if w not in asked] or [w for w, _ in words]
            pane = _recycle(pane, lid, extra, grammar_old, grammar_new)
            pane = pane[:i + 6] + '\n' + sec + pane[i + 6:]
            pane = re.sub(r'(<nav class="lesson-nav">\s*)', lambda x: x.group(1) + '<a href="#%s">%s</a>' % (sid, LABEL), pane, count=1)
            s = s[:pos[0]] + pane + s[pos[1]:]
            d['sections'] = [{'id': sid, 'label': LABEL}] + [x for x in d.get('sections', []) if x.get('id') != sid]
            added += 1
    m, _ = _read(s, 'platform-data')
    s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False).replace('</', '<\\/') + s[m.end(2):]
    return s, added
