"""Урок по статье: статья — главная часть. Ученик читает оригинал по ссылке (текст не копируется),
а на платформе по каждой части: суть, разговорные фразы из статьи с нашими примерами, отработка, разбор."""
import html as _h
import re

from kit import Ids, bank, deck, e, ex_gaps, ex_select, lines, mc, rubric, section, send_box, talk, intro

SECTION = re.compile(r'<section class="step" id="([^"]+)" data-label="([^"]*)">.*?\n</section>', re.S)


def _button(url, name):
    return ('<p style="text-align:center;margin:14px 0"><a class="btn" href="%s" target="_blank" rel="noopener">📰 Open the article: %s</a></p>'
            % (_h.escape(url), e(name)))


def parts(prefix, code, url, name, items):
    """items: dict(title, find, gist:[(q, options)], phrases:[(phrase, meaning, ru, example, emoji, gap)], ask:[(q, starter)])
    gap: (before, after) — своё предложение с пропуском для этой фразы."""
    ids = Ids(prefix + '-art')
    out = []
    for n, p in enumerate(items, 1):
        cards = [(w, d, ru, ex, em) for w, d, ru, ex, em, _ in p['phrases']]
        words = [w for w, *_ in p['phrases']]
        options = lambda i: [words[i], words[(i + 1) % len(words)], words[(i + 2) % len(words)]]
        body = (rubric('a', 'Read the article: %s Don\'t translate every word.' % p['find'], p['find_ru'])
                + _button(url, name)
                + rubric('b', 'What did you understand?', 'Что вы поняли?')
                + deck('The idea · Суть', [mc(ids('g'), q, o, 0) for q, o in p['gist']])
                + rubric('c', 'Find these phrases in the article. Tap, listen, repeat.', 'Найдите эти фразы в статье. Нажмите, послушайте, повторите.')
                + bank(code, p['title'], cards)
                + rubric('d', 'Which phrase means this?', 'Какая фраза это значит?')
                + ex_select(ids, [(p['phrases'][i][1] + ' →', words[i], options(i), '') for i in range(len(words))])
                + rubric('e', 'Use the phrase. Change the form if you need to.', 'Вставьте фразу в нужной форме.')
                + ex_gaps(ids, [(g[0], g[1], g[2], words[i]) for i, g in reversed([(i, x[5]) for i, x in enumerate(p['phrases'])])], size=18)
                + rubric('f', 'Let\'s analyse. Answer with your teacher and use the phrases.', 'Разбираем: отвечайте, используя фразы.')
                + talk('v', p['ask'])
                + lines(ids, ['The sentence in the article that stayed with me…', 'My own sentence with a new phrase: …']))
        key = 'art%d' % n
        sid = '%s-%s' % (prefix, key)
        out.append((sid, 'Reading', section(sid, 'Reading', 'The article · part %d: %s' % (n, p['title']), '15 min', body)))
    allp = [x for p in items for x in p['phrases']]
    hid = Ids(prefix + '-arthw')
    sid = prefix + '-hw-phrases'
    body = (intro('📰', 'Homework: phrases from the article.', '10 minutes', 'Домашнее задание: фразы из статьи.')
            + rubric('a', 'Write the phrase.', 'Впишите фразу.')
            + ex_gaps(hid, [(x[2] + ' —', x[0], '', '') for x in allp[::2]], size=18)
            + rubric('b', 'Tell the article to a friend: 5–6 sentences with four phrases.', 'Перескажите статью: 5–6 предложений, четыре фразы.')
            + lines(hid, ['The article is about…', 'The author thinks…', 'What I liked…', 'I agree / disagree because…']) + send_box())
    hw = (sid, 'Homework: phrases', section(sid, 'Homework: phrases', 'phrases', '10 min', body))
    return out, hw


def rebuild(meta, pane, prefix, order, new, drop=(), route_title=None):
    """Переставить разделы урока: order — ключи без префикса; drop — убрать; new — [(sid, label, html)]."""
    found = [(m.group(1), m.group(2), m.group(0)) for m in SECTION.finditer(pane)]
    first, last = SECTION.search(pane).start(), list(SECTION.finditer(pane))[-1].end()
    key = lambda sid: sid[len(meta['id']) + 1:] if sid.startswith(meta['id'] + '-') else sid[len(prefix) + 1:]
    by = {key(s[0]): s for s in found + new}
    missing = [k for k in by if k not in order and k not in drop]
    if missing:
        raise ValueError('разделы без места: %s' % missing)
    secs = [by[k] for k in order if k in by]
    head, tail = pane[:first], pane[last:]
    nav = ''.join('<a href="#%s">%s</a>' % (s[0], _h.unescape(s[1]).replace('&', '&amp;')) for s in secs if not s[0].endswith('-games'))
    head = re.sub(r'(<nav class="lesson-nav">\s*).*?(\s*</nav>)', lambda m: m.group(1) + nav + m.group(2), head, flags=re.S)
    body = '\n\n'.join(s[2] for s in secs)
    # карта урока в начале — по новому порядку
    from kit import EMOJI
    plan = ''.join('<li><span>%s</span>%s</li>' % (EMOJI.get(s[1], '⭐'), re.search(r'<h2>(.*?)</h2>', s[2]).group(1))
                   for s in secs if not s[1].startswith('Homework') and s[1] != 'Games')
    body = re.sub(r'(<div class="route">.*?<ol>).*?(</ol></div>)', lambda m: m.group(1) + plan + m.group(2), body, count=1, flags=re.S)
    meta['sections'] = [{'id': s[0], 'label': s[1]} for s in secs]
    return meta, head + body + tail
