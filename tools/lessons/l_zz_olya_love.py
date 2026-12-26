"""Оля 2C «What Makes a Good Love Story?» (A2+, should / shouldn't), с фотографиями Ирины.
Тема навеяна эссе https://katerinascommonplace.substack.com/p/why-cant-we-write-romance-anymore
Текст для чтения написан заново, это не пересказ эссе. Структура урока та же, что в l_zz_follow.py."""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location('follow_base_love', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l_zz_follow.py'))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

base.TASKS = {row[0]: row[1:] for row in (line.split('|') for line in """olya|После should нет to и нет -s: He should listen.|Why doesn’t Ben like his book?|A love story [should] have a good ending.~совет: да|He shouldn’t [tell] lies.~tell|What should I read next|What is your favourite love story, a book or a film?|Do you believe in love at first sight?|What should a good partner do?|You want a love story. Say what you like and don’t like. Ask what you should read.|You work in a bookshop. Ask two questions and give two pieces of advice.|Your customer hates sad endings. Give new advice.|What should I read?|You should try a slow love story.""".splitlines())}
base.CONTEXT = {row[0]: row[1:] for row in (line.split('|') for line in """olya|The _ of this book is very simple.|My favourite _ is a shy doctor.|They fall in love very _.|He is _ when she talks to other men.|You can tell her a secret. You can _ her.|I like a happy _.""".splitlines())}

UNIT = """
olya|2C|A2|What Makes a Good Love Story?
Look at the man in the photo. What is he thinking? Do you like love stories?
plot:сюжет;character:персонаж;slowly:медленно;jealous:ревнивый;trust:доверять;ending:концовка
Anna|Ben|What are you reading, Ben?|A love story. My sister gave it to me.|Do you like it?|Not really. They fall in love on page two.|That’s very fast! What happens next?|He gets jealous, and they have the same fight again and again.|You should try a slower one. In my favourite book they are friends first.|Is it boring?|No. They talk, they help each other, and slowly they start to trust each other.|OK. Can I borrow it?|Of course. But you should give it back this time!
Who gave Ben the book?~His sister~Anna~His teacher / When do the people in his book fall in love?~On page two~At the end~After a year / What are they first in Anna’s book?~Friends~Neighbours~Enemies / What should Ben do with Anna’s book?~Give it back~Sell it~Read it twice
Marta works in a small bookshop. Many people ask her for a love story. She always asks one question first: do you want a fast story or a slow one? // In a fast story, two people see each other and fall in love at once. It is exciting. But then the writer has a problem: what can happen in the next three hundred pages? Often there are silly fights, and one short talk could stop them. // Marta likes slow stories more. The two people notice small things. He remembers how she drinks her tea. She waits for him when he is late. They make mistakes and say sorry. At the end, the reader believes them. // Some books show a very jealous man who controls a woman, and they call it love. Marta says readers should think about this. Love needs trust.
What does Marta ask first?~Fast or slow?~Long or short?~New or old? / What is the problem with a fast story?~There is not much left to happen~It is too long~It is too difficult / What does love need, Marta says?~Trust~Money~Jealousy
should · shouldn’t|Так даём совет и говорим, как было бы хорошо. Should — стоит, shouldn’t — не стоит. После них глагол без to и без s. В вопросе should встаёт вперёд: What should I read?|You should try it. → You shouldn’t read so late. → Should I read it?
A good story [should have/should to have] real characters. / The writer [should/shoulds] go slowly. / He shouldn’t [read/reads] her messages. / What [should I/I should] read next? / You love slow stories. You [should/shouldn’t] try this book. / He is very jealous. They [should/shouldn’t] talk about it.
Make a love story together. Choose two people, a place, how they meet and how it ends.|Спроси: What should happen next? Отвечай с should и shouldn’t.|They should … • He shouldn’t … • I like it when …
Напиши письмо (40–60 слов) герою или героине: 3 совета с should или shouldn’t и одно предложение о том, что тебе нравится в этой истории.
"""

PHOTOS = {  # раздел: (номер фото, подпись-задание)
    'start': (1, 'What is he thinking about?'),
    'words': (2, 'Is this a good present? Why?'),
    'read': (3, 'Is this a fast story or a slow one? Guess.'),
    'discuss': (5, 'What are they doing? Would you like a day like this?'),
    'talk': (6, 'Tell their love story. How did they meet?'),
    'hw-prep': (4, 'Who is this letter from? Now write your own.'),
}


def figure(n, caption):
    return ('<figure style="margin:14px auto;max-width:520px;text-align:center">'
            '<img src="img/olya-love-%d.jpg" alt="" loading="lazy" decoding="async" style="display:block;width:100%%;height:auto;max-height:560px;object-fit:contain;border-radius:14px">'
            '<figcaption style="margin-top:8px">%s</figcaption></figure>' % (n, caption))


def build():
    meta, pane, vocab = base.build_one(UNIT.strip(), 'n2')
    for key, (n, caption) in PHOTOS.items():
        start = pane.index('<section class="step" id="n2-olya-%s"' % key)
        at = pane.index('</span></div>', start) + len('</span></div>')  # сразу под заголовком раздела
        pane = pane[:at] + '\n    ' + figure(n, caption) + pane[at:]
    # общие вопросы шаблона заменяем на вопросы по теме
    for old, new in [('What about you?', 'Who is your favourite couple in a book or film?'),
                     ('What else do you need?', 'What makes a story boring?'),
                     ('Can you show me another way?', 'Is a book better than a film?'),
                     ('Why? • Can you show me? • And you?', 'Why? • Can you give an example? • And you?')]:
        start = pane.index('id="n2-olya-discuss"')
        end = pane.index('</section>', start)
        body = pane[start:end]
        if old == 'What about you?':
            i = body.find('One more round')
            body = body[:i] + body[i:].replace(old, new, 1)
        else:
            body = body.replace(old, new)
        pane = pane[:start] + body + pane[end:]
    return [(meta, pane, vocab)]
