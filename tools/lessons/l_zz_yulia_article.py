"""Юля К 3C «Seen, Not Consumed» (B1, relative clauses) — урок по статье The Shift об Эмме Уотсон.
https://theshiftison.substack.com/p/emma-watson-the-graduate-and-the
Полный формат kit.std. Текст для чтения и аудио написаны заново по фактам статьи, цитат нет."""
from flex import *
import article

URL = 'https://theshiftison.substack.com/p/emma-watson-the-graduate-and-the'


def p(phrase, meaning, ru_, example, emoji, before, answers, after):
    return (phrase, meaning, ru_, example, emoji, (before, answers, after))


ARTICLE = [
    {'title': 'a new chapter', 'find': 'the beginning, about her studies and her break from acting.', 'find_ru': 'Прочитайте начало: об учёбе и перерыве в кино.',
     'gist': [('What has she just completed?', ["a master's degree", 'a new film', 'a world tour']),
              ('When did she leave acting for a while?', ['at a very successful moment', 'when nobody wanted to hire her', 'before her first film']),
              ('What is she creating now?', ['an institute for storytelling', 'a fashion brand', 'a film studio'])],
     'phrases': [
         p('to open up', 'to talk honestly about your feelings', 'открыться, рассказать о чувствах', 'He rarely opens up about his family.', '🤝', 'After a cup of tea she began to', ['open up'], '.'),
         p('at the height of', 'at the most successful moment of', 'на пике (чего-то)', 'She quit at the height of her career.', '🏔️', 'He left the team', ['at the height of'], 'his success.'),
         p('to chart your own course', 'to decide your own way in life', 'идти своим путём', 'My sister wants to chart her own course.', '🧭', "I don't want to copy my parents; I want to", ['chart my own course'], '.'),
         p('to come down to', 'to be, in the end, about one main thing', 'сводиться к', 'It all comes down to time.', '🎯', 'In the end, my choice', ['came down to', 'comes down to'], 'money.')],
     'ask': [('Why can it be hard to stop when everything is going well?', 'It can be hard because…'), ('Have you ever charted your own course?', 'Yes, when I…'),
             ('Is a second degree a good use of time for an adult?', 'For me, it comes down to…')]},
    {'title': 'living or performing?', 'find': 'the part about her public image, social media and ageing.', 'find_ru': 'Прочитайте о публичном образе, соцсетях и возрасте.',
     'gist': [('What became heavy for her?', ['her public image', 'her university books', 'her old friends']),
              ('What worries her about social media?', ['People perform their lives instead of living them.', 'It is too expensive.', 'Nobody reads long posts.']),
              ('What does she value about the way she looks?', ['looking like herself', 'looking younger than everyone', 'following every trend'])],
     'phrases': [
         p('to put someone in a box', 'to give someone one simple label', 'загонять в рамки', "Don't put me in a box.", '📦', "People love to", ['put us in a box', 'put me in a box', 'put people in a box'], ': «the quiet one», «the funny one».'),
         p('in the moment', 'paying attention to what is happening now', 'здесь и сейчас', 'Put your phone away and be in the moment.', '⏳', "When I dance, I'm completely", ['in the moment'], '.'),
         p('front and center', 'in the most noticeable place', 'на самом виду, в центре внимания', 'His photo was front and center.', '🔦', 'The new book was', ['front and center'], 'in the shop window.'),
         p('in the first place', 'at the very beginning; at all', 'изначально, вообще', "Why did we go there in the first place?", '🔙', "Why did you post it", ['in the first place'], '?')],
     'ask': [('What box do people sometimes put you in?', 'People often think I am…'), ('When is it easy for you to be in the moment?', "I'm in the moment when…"),
             ('Is it possible to post and really live at the same time?', 'I think… because…')]},
    {'title': 'being seen', 'find': 'the end, about being witnessed, trust and her plans.', 'find_ru': 'Прочитайте конец: о том, чтобы тебя видели, о доверии и планах.',
     'gist': [('What is better for her than being consumed?', ['being truly seen', 'being very popular', 'being completely alone']),
              ('What does a strong community need?', ['trust', 'fame', 'competition']),
              ('How does she see her graduation?', ['as a beginning', 'as the end of learning', 'as a mistake'])],
     'phrases': [
         p('to move on', 'to leave something behind and start the next thing', 'двигаться дальше', "It was a hard year, but I've moved on.", '🚶', "She lost that job, but she quickly", ['moved on'], '.'),
         p('all along', 'from the beginning, the whole time', 'всё это время', 'You knew it all along!', '🕰️', 'The answer was in front of me', ['all along'], '.'),
         p('to look forward to', 'to feel happy about something in the future', 'ждать с нетерпением', "I'm looking forward to the holidays.", '🎈', "I'm really", ['looking forward to'], 'seeing you.'),
         p('to put your name to', 'to support something openly as yours', 'поставить своё имя, поддержать открыто', "I won't put my name to that.", '✍️', 'She only wants to', ['put her name to'], 'projects she believes in.')],
     'ask': [('Who really sees you, not only your photos?', 'My… really sees me because…'), ('What are you looking forward to?', "I'm looking forward to…"),
             ('Would you put your name to an idea that is unpopular?', 'I would if…')]},
]


PHOTOS = {  # раздел: (номер фото, подпись-задание с relative clauses)
    'lead': (4, 'A woman who has been famous since childhood. What do you think she is like?'),
    'listen1': (5, 'What is she thinking about? Guess before you listen.'),
    'guess': (6, 'Describe the things: a bag which… · shoes that… · Who is the woman whose things are here?'),
    'art2': (1, 'She is someone who has turned away from the camera. Why might a person do that?'),
    'speaking': (2, 'This is a moment which nobody needs to post. What moments do you keep for yourself?'),
    'writing': (3, 'Find a quiet place where you can write.'),
}


def figure(n, caption):
    return ('<figure style="margin:14px auto;max-width:520px;text-align:center">'
            '<img src="img/yulia-3c-%d.jpg" alt="" loading="lazy" decoding="async" style="display:block;width:100%%;height:auto;max-height:560px;object-fit:contain;border-radius:14px">'
            '<figcaption style="margin-top:8px">%s</figcaption></figure>' % (n, caption))


def build():
    meta, pane, vocab = _lesson()
    parts, hw = article.parts('yk3c', '3C', URL, 'The Shift', ARTICLE)
    order = 'lead art1 art2 art3 vocab listen1 grammar practice guess speaking mix pron writing check hw-prep hw-grammar hw-phrases games'.split()
    keys = [x['id'][len('yk3c-'):] if x['id'].startswith('yk3c-') else x['id'] for x in meta['sections']]
    meta, pane = article.rebuild(meta, pane, 'yk3c', order, parts + [hw], drop=('read',))
    for part in ARTICLE:
        vocab.update({w: {'ru': r, 'example': ex} for w, _, r, ex, _, _ in part['phrases']})
    meta['minutes'] = '2 занятия по 60 минут'
    for key, (n, caption) in PHOTOS.items():
        start = pane.index('<section class="step" id="yk3c-%s"' % key)
        at = pane.index('</span></div>', start) + len('</span></div>')  # под заголовком раздела
        pane = pane[:at] + '\n    ' + figure(n, caption) + pane[at:]
    return [(meta, pane, vocab)]


def _lesson():
    return std({
        'id': 'yulia-k-next-3c', 'prefix': 'yk3c', 'owner': 'yulia-k', 'code': '3C', 'title': 'Seen, Not Consumed', 'level': 'B1',
        'category': 'Fame & second acts', 'minutes': '90 min', 'date': '2027-01-18',
        'grammar': 'relative clauses: who, which, that, where, whose',
        'gvp': {'g': 'defining relative clauses: who / which / that / where / whose', 'v': 'fame, study and changing direction',
                'p': 'no pause inside a defining relative clause'},
        'eyebrow': 'IRIS SCHOOL · Юля · урок 3C', 'tags': ['B1', 'Relative clauses', 'Fame', 'Article'],
        'lead': 'Emma Watson became famous as a child. Later she stepped away from the cameras, went back to university and started new projects. '
                'Why would someone who has everyone\'s attention choose to do that?',
        'think': ('Would you like to be famous? What is one thing you would lose?', 'Хотели бы вы быть знаменитой? Что вы бы потеряли?',
                  ['I would / wouldn\'t like to…', 'I would lose…', 'But I could…']),
        'aims': ['understand two people discussing an article', 'use 10 words about fame, study and change', 'describe people, things and places with who, which, that, where and whose',
                 'read a short profile and give your opinion about it', 'talk about a change of direction in your own life'],
        'listen': {'title': 'a podcast about second acts', 'task': 'Listen once. Do Kate and Ben agree at the end?', 'task_ru': 'Согласны ли Кейт и Бен в конце?',
                   'head': 'Podcast «The Second Act»', 'names': {'f4': 'Kate', 'm3': 'Ben'}, 'emoji': '🎧',
                   'lines': [
            ('f4', "Welcome to The Second Act, the podcast about people who change direction. Ben, who are we talking about today?"),
            ('m3', "Emma Watson. I've just read a long profile of her in a newsletter called The Shift."),
            ('f4', "The actress who played Hermione? I grew up with those films. What's she doing now?"),
            ('m3', "A lot of things, actually. She's finished a master's degree in creative writing at Oxford."),
            ('f4', "Hang on. Didn't she already have a degree?"),
            ('m3', "Yes, in English literature, from Brown University in the United States. She finished that in twenty fourteen."),
            ('f4', "So why go back? She's someone who could do anything she wants."),
            ('m3', "Maybe that's the point. After the film Little Women, she stepped away from acting for about eight years."),
            ('f4', "Eight years! That's a long time in an industry where people forget you quickly."),
            ('m3', "True. But the article says she felt stuck. There was a public image of her which was hard to escape."),
            ('f4', "I can understand that. Imagine being a person whose face everybody recognises. You can't try something new and be bad at it."),
            ('m3', "Exactly. So she started writing. She kept a journal for a year, and it became a play with just one performer."),
            ('f4', "A one-woman play? That sounds more frightening than a film. There's nowhere to hide."),
            ('m3', "And she's also creating an institute for public storytelling. It's still being set up."),
            ('f4', "What does she mean by public storytelling?"),
            ('m3', "As I understand it, it's about helping people tell their stories, especially people who don't usually get the chance."),
            ('f4', "All right, but here's my problem. It's easy to step back when you're already rich and famous. A nurse can't disappear for eight years."),
            ('m3', "That's a fair point. The article does mention access. She wants opportunities which don't depend on how much money you have."),
            ('f4', "Good. And what about social media? Has she disappeared from that, too?"),
            ('m3', "She's careful with it. One idea I liked is the difference between being seen and being consumed."),
            ('f4', "Explain that to me."),
            ('m3', "When a friend really sees you, they pay attention to who you are. When an audience consumes you, they just want more photos and more news."),
            ('f4', "Hmm. I sometimes post things from a concert when I should simply be enjoying it."),
            ('m3', "Me too. I record the moment which I'm supposed to be living."),
            ('f4', "So we agree on that, at least. I still think money makes a second act much easier."),
            ('m3', "It does. But courage matters as well. Money doesn't write the play for you."),
            ('f4', "Fine. Half a point to you. Listeners, tell us: what would your second act be?")],
                   'gist': ('At the end, Kate and Ben…', ['agree on some things, but not everything', 'agree about everything', 'completely disagree'], 0),
                   'details': [('Where did Emma study creative writing?', ['at Oxford', 'at Brown', 'in Paris'], 0),
                               ('How long did she step away from acting?', ['about eight years', 'about two years', 'about twelve years'], 0),
                               ('What became a one-woman play?', ['a journal', 'a film script', 'a newspaper interview'], 0),
                               ('What is Kate\'s main objection?', ['Money makes a break much easier.', 'Acting is not a real job.', 'Writing is too easy.'], 0),
                               ('What does Ben often do at important moments?', ['record them', 'forget them', 'avoid them'], 0)],
                   'notes': [('She got her first degree from Brown in', ['2014', 'twenty fourteen'], '.'), ('The public storytelling', ['institute'], 'is still being set up.'),
                             ('There is a difference between being seen and being', ['consumed'], '.'), ('Money doesn\'t write the', ['play'], 'for you.')]},
        'vocab': {'title': 'fame, study and change', 'theme': 'Second acts', 'cards': [
            ('to step away', 'to stop doing something for some time', 'отойти от дел', 'She stepped away from acting.', '⏸️'),
            ("a master's degree", 'a second university degree', 'степень магистра', "He's doing a master's degree.", '🎓'),
            ('a public image', 'the way people see a famous person', 'публичный образ', 'Her public image was hard to change.', '🎭'),
            ('to stay relevant', 'to remain interesting and important to people', 'оставаться актуальным', 'Brands try hard to stay relevant.', '🔁'),
            ('attention', 'when people watch or listen to you', 'внимание', 'Children need attention.', '👀'),
            ('to feel trapped', "to feel that you can't get out", 'чувствовать себя в ловушке', 'I felt trapped in my old job.', '🪤'),
            ('a journal', 'a book where you write about your life', 'дневник', 'I write in my journal at night.', '📓'),
            ('a performer', 'a person who entertains an audience', 'исполнитель, артист', 'She is a brilliant performer.', '🎭'),
            ('access', 'the chance to use or join something', 'доступ', 'Everyone should have access to books.', '🤝'),
            ('courage', 'the ability to do something that frightens you', 'смелость', 'It takes courage to start again.', '🌱')],
            'match': [('to stop doing something for some time →', 'to step away', ['to step away', 'to stay relevant', 'to feel trapped'], ''),
                      ('the way people see a famous person →', 'a public image', ['a public image', 'access', 'a journal'], ''),
                      ('a book where you write about your life →', 'a journal', ['a journal', "a master's degree", 'a performer'], ''),
                      ('the chance to use or join something →', 'access', ['access', 'attention', 'courage'], ''),
                      ('to remain interesting to people →', 'to stay relevant', ['to stay relevant', 'to step away', 'to feel trapped'], '')],
            'gaps': [('It takes', ['courage'], 'to start again at forty.'), ('The singer loves the', ['attention'], 'of the crowd.'),
                     ('I felt', ['trapped'], 'in my old job, so I left.'), ("She has just finished her master's", ['degree'], '.')]},
        'notice': ('Look at the sentences from the podcast. Which word points to a person, a thing, a place or a possession?', 'Что указывает на человека, вещь, место, принадлежность?',
                   ['An actress <mark>who</mark> played Hermione.', 'A public image <mark>which</mark> was hard to escape.',
                    'An industry <mark>where</mark> people forget you quickly.', 'A person <mark>whose</mark> face everybody recognises.'],
                   [('Which word is for a person?', ['who', 'which', 'where'], 0), ('Which word is for a thing?', ['which', 'who', 'whose'], 0),
                    ('«whose» shows…', ['possession: чей', 'a place', 'a time'], 0)]),
        'grammar': {'title': 'relative clauses', 'head': 'who · which · that · where · whose',
                    'idea': 'Придаточное с <b>who / which / that / where / whose</b> говорит, <b>какой именно</b> человек, предмет или место: по-русски «который». '
                            'Запятые не нужны.',
                    'choose': [('человек', 'who / that'), ('вещь', 'which / that'), ('место, «там, где»', 'where'), ('«чей»', 'whose + существительное')],
                    'rows': [[('a woman', 'a'), ('who', 'c'), ('writes', 'd'), ('plays', 'b')], [('a play', 'a'), ('which', 'c'), ('has', 'd'), ('one actor', 'b')],
                             [('a city', 'a'), ('where', 'c'), ('she', 'a'), ('studied', 'd')], [('a man', 'a'), ('whose', 'c'), ('films', 'a'), ('won prizes', 'd')]],
                    'note': 'Не повторяйте подлежащее: the woman who <s>she</s> lives next door. «What» не заменяет which: the book that I read.',
                    'examples': [('🎭', 'She is an actress who also writes.'), ('📓', 'She kept a journal which became a play.'),
                                 ('🏛️', 'Oxford is the place where she studied writing.'), ('👀', 'He is a man whose face everyone knows.')],
                    'traps': [('The girl which played Hermione is an adult now.', 'The girl who played Hermione is an adult now.', 'Человек → who.'),
                              ('I know a singer who she lives here.', 'I know a singer who lives here.', 'Без второго подлежащего.'),
                              ("That's the writer who's book I love.", "That's the writer whose book I love.", "who's = who is, whose = чей.")],
                    'ex1': ('Complete with who, which, where or whose.', 'Вставьте who, which, where или whose.', [
                        ('A performer is a person', ['who', 'that'], 'entertains people.', ''), ('A journal is a book', ['which', 'that'], 'you write in.', ''),
                        ('A university is a place', ['where'], 'you can do a degree.', ''), ("She's a woman", ['whose'], 'face everybody knows.', ''),
                        ("It's a job", ['which', 'that'], 'takes courage.', ''), ('I have a friend', ['who', 'that'], 'left her office job to paint.', '')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['She is', 'an actress', 'who', 'loves books.'], 'She is an actress who loves books.'),
                                                                                (['This is', 'the café', 'where', 'I write.'], 'This is the café where I write.'),
                                                                                (['He is', 'the man', 'whose', 'story', 'moved me.'], 'He is the man whose story moved me.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': 'after the spotlight', 'task': 'Read. Choose the best title in your head, then check: what did she go looking for?', 'task_ru': 'Что она искала?',
                  'head': 'After the spotlight', 'small': 'written for this lesson · based on a cover story in The Shift (theshiftison.substack.com)', 'text': [
                      'For many people, Emma Watson is still the schoolgirl who carried heavy books around a magic castle. That is the problem with becoming famous very young: the public remembers one version of you, even when you have grown up.',
                      'After Little Women, Watson did not make another film for years. A profile in The Shift describes a period in which she studied, wrote and asked herself what staying relevant really means. Being visible all the time is one answer. It is not the only one.',
                      'She went to Oxford, where she completed a master\'s degree in creative writing. She also worked there as a visiting professor and spent a semester at the University of Southern California. A journal that she had kept for a year grew into a play with a single performer.',
                      'Her newest plan is an institute whose subject is public storytelling. The idea behind it is that people should be able to learn and take part even if they cannot pay much.',
                      'The article also raises a question for all of us, not only for stars. Social media makes it easy to record a life instead of living it. Do the people who follow us really see us, or do they simply want the next picture?'],
                  'tf': [('People often remember a famous child as one character.', True), ('Watson made several films just after Little Women.', False),
                         ('She studied creative writing at Oxford.', True), ('Her play was written for a large group of actors.', False),
                         ('The article asks a question about ordinary people, too.', True)],
                  'gaps': ('Find the relative words in the text.', 'Найдите в тексте who / which / where / whose.', [
                      ('She is still the schoolgirl', ['who'], 'carried heavy books.', ''), ('She went to Oxford,', ['where'], "she completed a master's degree.", ''),
                      ('Her newest plan is an institute', ['whose'], 'subject is public storytelling.', '')])},
        'extra': [('guess', 'Speaking', 'define it, guess it', '8 min', lambda ids:
                   rubric('a', 'Describe a person, a thing or a place with a relative clause. Your teacher guesses. Then swap.', 'Опишите с who / which / where / whose, преподаватель угадывает.')
                   + lines(ids, ["It's a person who…", "It's a thing which…", "It's a place where…", "It's someone whose…"])
                   + phrases(["It's someone who…", "It's something that you use to…", 'Do you mean…?', 'Give me one more clue.']), 'grammar')],
        'mix': {'title': 'comments under the article', 'task': 'A reader posts comments. Correct the mistakes.', 'task_ru': 'Исправьте ошибки.',
                'items': [('She is an actress which I admire. →', ['She is an actress who I admire.', 'She is an actress that I admire.', 'She is an actress I admire.']),
                          ('I like people who they try new things. →', ['I like people who try new things.', 'I like people that try new things.']),
                          ('Oxford is the city which she studied. →', ['Oxford is the city where she studied.']),
                          ("He's a performer who's songs I love. →", ["He's a performer whose songs I love.", 'He is a performer whose songs I love.'])]},
        'auction': [('She is a woman who writes plays.', True, ''), ("That's the film who made her famous.", False, "That's the film which made her famous."),
                    ("This is the room where I work.", True, ''), ('I met a man which speaks five languages.', False, 'I met a man who speaks five languages.'),
                    ('The book that I read was excellent.', True, ''), ('A star is someone whose life is public.', True, ''),
                    ("It's a job that it takes courage.", False, "It's a job that takes courage."), ("That's the girl who's bag is red.", False, "That's the girl whose bag is red.")],
        'pron': {'title': 'one smooth phrase', 'task': 'Say each sentence in one breath: no pause before who, which or where.', 'task_ru': 'Без паузы перед who, which, where.',
                 'list': [('a woman who writes', 'a <u>WO</u>man who <u>WRITES</u>'), ('the place where I work', 'the <u>PLACE</u> where I <u>WORK</u>'),
                          ('a man whose face we know', 'a <u>MAN</u> whose <u>FACE</u> we <u>KNOW</u>')],
                 'pick': [('whose', 'whose', ['whose', 'who', 'those']), ('courage', 'courage', ['courage', 'carriage', 'college']), ('access', 'access', ['access', 'excess', 'actress'])]},
        'speaking': {'title': 'attention and second acts', 'questions': ['Who is a famous person whose choices you respect?', 'Is it possible to stay relevant without social media?',
                                                                        'What is the difference between being seen and being watched?', 'Is Kate right that money makes a second act easier?',
                                                                        'When do you record a moment instead of enjoying it?', 'Would you study again? What would you choose?'],
                     'phrases': ['I admire people who…', 'The thing which worries me is…', 'I see your point, but…', 'For me, it depends on…'],
                     'task': ('Present your second act.', 'Расскажите о своей «второй главе».')},
        'task': {'task': 'Imagine you have one free year. Plan your second act: what you would stop, what you would learn, where you would go and who would help you.',
                 'task_ru': 'Один свободный год: что бросите, чему научитесь, куда поедете, кто поможет.',
                 'plan': ["One thing which I'd stop doing: …", "A skill that I'd learn: …", "A place where I'd go: …", "A person who would help me: …", "A thing which might frighten me: …"],
                 'report': ["My second act is about…", "I'd go to a place where…", "I'd learn from someone who…", 'It takes courage, but…']},
        'writing': {'title': 'a short comment', 'task': 'Write a comment under the article (80–100 words): is stepping away brave or easy for a famous person? Use three relative clauses.', 'task_ru': '80–100 слов, три придаточных.',
                    'example': "I think it is both. Someone who already has money can take a break without worrying about rent, which most of us can't do. "
                               "However, a person whose face is known everywhere takes a risk when she tries something new. People who expect the old version may laugh. "
                               "For me, the bravest part is the play, because a theatre is a place where you can't stop and film the scene again.",
                    'placeholders': ['In my opinion, …', 'Someone who…', 'However, …', 'A thing which…', 'For me, …']},
        'cans': [('I can follow a conversation about an article', 'понять разговор о статье'), ('I can use 10 words about fame and change', 'использовать 10 слов по теме'),
                 ('I can use who, which, where and whose', 'использовать who, which, where, whose'), ('I can give my opinion and answer an objection', 'высказать мнение и ответить на возражение')],
        'hw': {'words_select': [("to feel that you can't get out →", 'to feel trapped', ['to feel trapped', 'to step away', 'to stay relevant'], ''),
                                ('a person who entertains an audience →', 'a performer', ['a performer', 'a journal', 'access'], ''),
                                ('the ability to do something frightening →', 'courage', ['courage', 'attention', 'a public image'], '')],
               'listen': [('relevant', 'relevant', ['relevant', 'elegant', 'relative']), ('attention', 'attention', ['attention', 'intention', 'attraction']), ('journal', 'journal', ['journal', 'journey', 'general'])],
               'words_gaps': [('She stepped', ['away'], 'from acting.'), ('His public', ['image'], 'is very different from real life.'), ('Everyone needs', ['access'], 'to education.')],
               'gaps': ('who, which, where or whose?', 'Вставьте слово.', [('A library is a place', ['where'], 'you can read.', ''), ('A director is a person', ['who', 'that'], 'makes films.', ''),
                                                                          ('I have a friend', ['whose'], 'sister is an actress.', ''), ('This is the song', ['which', 'that'], 'I love.', ''),
                                                                          ("She's the teacher", ['who', 'that'], 'helped me.', '')]),
               'fix': [('The man which lives here is a writer. →', ['The man who lives here is a writer.', 'The man that lives here is a writer.']),
                       ('This is the house where I grew up in. →', ['This is the house where I grew up.']), ('I want a job what is creative. →', ['I want a job which is creative.', 'I want a job that is creative.'])],
               'order': [(['I admire', 'people', 'who', 'start again.'], 'I admire people who start again.'), (['It is', 'a story', 'which', 'makes me think.'], 'It is a story which makes me think.')]},
        'talk': {'v': [('Which famous person has a very strong public image?', 'I think… because…'), ('Have you ever stepped away from something?', 'Yes, I stepped away from…'),
                       ('Where do you usually get attention, and do you like it?', 'I get attention at…'), ('What takes courage in your life?', 'For me, it takes courage to…')],
                 'g': [('Describe a teacher who helped you.', 'I had a teacher who…'), ('Describe a place where you can think.', "There's a place where…"),
                       ('Describe something which you want to learn.', "It's something which…"), ('Is there a person whose life looks perfect online?', 'I know someone whose…')]},
        'case': {'bad': [('She is an actress which writes.', 'She is an actress who writes.'), ('I like people who they try.', 'I like people who try.'),
                         ('This is the city which I was born.', 'This is the city where I was born.')],
                 'ok': ['A performer is someone who entertains.', 'Oxford is where she studied.', 'He is a man whose face we know.', 'I kept a journal which helped me.']},
    })
