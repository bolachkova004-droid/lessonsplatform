"""Оля 2C «What Makes a Good Love Story?» (A2+, should / shouldn't), с фотографиями Ирины.
Тема навеяна эссе https://katerinascommonplace.substack.com/p/why-cant-we-write-romance-anymore
Главная часть урока — сама статья: читаем оригинал по ссылке и разбираем фразы (article.py)."""
import importlib.util
import os
import article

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
    'art1': (3, 'Is this a fast story or a slow one? Guess.'),
    'discuss': (5, 'What are they doing? Would you like a day like this?'),
    'talk': (6, 'Tell their love story. How did they meet?'),
    'hw-prep': (4, 'Who is this letter from? Now write your own.'),
}


def figure(n, caption):
    return ('<figure style="margin:14px auto;max-width:520px;text-align:center">'
            '<img src="img/olya-love-%d.jpg" alt="" loading="lazy" decoding="async" style="display:block;width:100%%;height:auto;max-height:560px;object-fit:contain;border-radius:14px">'
            '<figcaption style="margin-top:8px">%s</figcaption></figure>' % (n, caption))


URL = 'https://katerinascommonplace.substack.com/p/why-cant-we-write-romance-anymore'


def p(phrase, meaning, ru_, example, emoji, before, answers, after):
    return (phrase, meaning, ru_, example, emoji, (before, answers, after))


# статья сложнее A2+: в каждой части сначала опора по-русски, читаем выборочно
ARTICLE = [
    {'title': 'love too fast', 'find': 'the beginning, about love that happens at once.',
     'find_ru': 'Прочитайте начало. Подсказка: автору не нравится, что герои влюбляются с первой страницы.',
     'gist': [('What is the writer unhappy about?', ['many new love stories are not good', 'books are too expensive', 'nobody reads today']),
              ('What does she not like in these stories?', ['love at once', 'long books', 'happy endings']),
              ('How does real love grow, for her?', ['slowly', 'in one minute', 'only online'])],
     'phrases': [
         p('to fall for someone', 'to start to love someone', 'влюбиться в кого-то', 'I think I am falling for him.', '❤️', 'She', ['fell for'], 'him last summer.'),
         p('to lock eyes', 'to look into each other\'s eyes', 'встретиться взглядом', 'They locked eyes in the café.', '👀', 'We', ['locked eyes'], 'and both smiled.'),
         p('to get past', 'to continue after a difficult point', 'продвинуться дальше', "I can't get past page ten.", '📖', 'The book is boring. I can\'t', ['get past'], 'chapter two.'),
         p('to get obsessed', 'to think about something all the time', 'помешаться, увлечься', 'You will get obsessed with this series.', '😵', 'Be careful: you can', ['get obsessed'], 'with this game.')],
     'ask': [('Do you believe in love at first sight?', 'Yes, I do, because… / No, I don\'t, because…'), ('Is there a book or series you got obsessed with?', 'I got obsessed with…'),
             ('Should a love story start slowly?', 'It should… because…')]},
    {'title': 'love or control?', 'find': 'the part about dark romance.', 'find_ru': 'Прочитайте часть о «тёмных» романах. Главная мысль: контроль и грубость — это не любовь.',
     'gist': [('What does the writer say about control in love stories?', ['It should not look like love.', 'It is very romantic.', 'It is always funny.']),
              ('What should a dark story do, for her?', ['make the reader think', 'make bad behaviour look nice', 'be very short'])],
     'phrases': [
         p('dressed up as', 'made to look like something else', 'замаскированный под', 'It is control dressed up as love.', '🎭', 'It was an advert', ['dressed up as'], 'advice.'),
         p('to go through the wringer', 'to have a very hard time', 'пройти через тяжёлое', "She has been through the wringer this year.", '🌧️', 'Poor Tom has been', ['through the wringer'], 'this month.'),
         p('for the sake of', 'only because of, in order to get', 'ради', "Don't fight for the sake of fighting.", '🎯', 'He changed the ending', ['for the sake of'], 'money.'),
         p('to hook someone', 'to catch someone\'s interest completely', 'зацепить, увлечь', 'The first page hooked me.', '🎣', 'The story', ['hooked'], 'me at once.')],
     'ask': [('What behaviour is not love? Give advice.', 'A partner shouldn\'t…'), ('What should a friend do if her partner reads her messages?', 'She should…'),
             ('What hooks you in a story?', 'I am hooked when…')]},
    {'title': 'good love stories', 'find': 'the end: her examples and her wish.', 'find_ru': 'Прочитайте конец: какие книги она советует и чего хочет.',
     'gist': [('What does the writer want to see again?', ['slow feelings and waiting', 'more magic', 'shorter books']),
              ('What does she do at the end?', ['asks readers for their opinion', 'says romance is finished', 'sells her own book'])],
     'phrases': [
         p('to bring back', 'to make something return', 'вернуть', 'Bring back old love letters!', '🔁', 'I want them to', ['bring back'], 'this TV show.'),
         p('to prove someone wrong', 'to show that someone is not right', 'доказать, что кто-то неправ', 'Prove me wrong!', '✅', 'I said he would be late, but he', ['proved me wrong'], '.'),
         p("it doesn't suck", "it isn't bad (very informal)", 'не отстой (очень разговорное)', "Try it: it doesn't suck.", '👍', 'The film is old, but', ["it doesn't suck"], '.'),
         p('a piece of the pie', 'a part of the money or success', 'кусок пирога, своя доля', 'Everyone wants a piece of the pie.', '🥧', 'Romance sells, so everyone wants', ['a piece of the pie'], '.')],
     'ask': [('Which love story should everyone read or watch?', 'You should… because…'), ('What should writers bring back?', 'They should bring back…'),
             ('Do you agree with the writer? Prove her wrong or right.', 'I agree / I don\'t agree because…')]},
]


def build():
    meta, pane, vocab = base.build_one(UNIT.strip(), 'n2')
    parts, hw = article.parts('n2-olya', '2C', URL, "the reader's commonplace", ARTICLE)
    order = ('start art1 art2 art3 words lex listen grammar lab voice discuss mission talk retry mix writing review '
             'hw-words hw-prep hw-phrases games').split()
    meta, pane = article.rebuild(meta, pane, 'n2-olya', order, parts + [hw], drop=('read',))
    for part in ARTICLE:
        vocab.update({w: {'ru': r, 'example': ex} for w, _, r, ex, _, _ in part['phrases']})
    meta['minutes'] = '2 занятия по 60 минут'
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
