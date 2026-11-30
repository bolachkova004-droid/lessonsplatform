"""Новые ученики 30 ноября 2026 — первые уроки, по образцу урока Дарьи (kit.std).

Ирина (A1–A2, по её словам — низкий уровень). Раньше учила английский почти каждый день — работала с туристами
из Австралии, потом бросила. Теперь хочет работать за рубежом: нужны все навыки, особенно чтение и письмо
(признаётся, что ленится читать и писать). Английский ей «не очень нравится» — поэтому короткие шаги, быстрые
успехи и всё про работу за границей. Первый урок — «проверка знаний»: тест уровня A1→B1 + самооценка + образец
письма, дальше present simple на теме «работа за границей» (собеседование, объявление о работе, короткое письмо).

Алексей (A1, английский только в школе; уровень ещё не проверяли). Английский нужен для работы, главная цель —
разговориться. Первый урок — знакомство на работе: глагол to be, много устных шагов (ролевая игра «кофе-брейк»,
вопросы преподавателю), короткая проверка того, что помнит со школы."""
from flex import *

DATE = '2026-12-01'


def irina():
    level_check = [
        ('My name ___ Irina.', ['is', 'am', 'are'], 0), ('___ you from Russia?', ['Are', 'Is', 'Do'], 0),
        ('She ___ in a hotel.', ['works', 'work', 'working'], 0), ('I ___ like coffee.', ["don't", "doesn't", 'not'], 0),
        ('There ___ two cafés near my house.', ['are', 'is', 'be'], 0), ('Yesterday I ___ to the cinema.', ['went', 'go', 'goed'], 0),
        ("I ___ swim, but I can't ski.", ['can', 'cans', 'can to'], 0), ('Look! It ___ .', ['is raining', 'rains', 'rain'], 0),
        ("Next year I'm ___ work abroad.", ['going to', 'will', 'go to'], 0), ('Moscow is ___ than Kazan.', ['bigger', 'more big', 'biggest'], 0),
        ('Have you ever ___ to Australia?', ['been', 'went', 'go'], 0), ('If I ___ more time, I would read more.', ['had', 'have', 'will have'], 0)]

    def level(ids):
        return (rubric('a', 'Quick level check: 12 questions, from easy to difficult. No stress — just choose. «I don\'t know» is OK: skip it!',
                       'Быстрая проверка: 12 вопросов от простого к сложному. Не переживайте: если не знаете — пропустите.')
                + deck('Level check · Проверка уровня', [mc('ir1-lc%d' % (i + 1), q, o, k) for i, (q, o, k) in enumerate(level_check)])
                + rubric('b', 'How easy is English for you? Be honest!', 'Насколько вам легко? Честно — это поможет выбрать уроки.')
                + opinion(ids, ['I understand when people speak English. <span class="ru-line">Понимаю на слух.</span>',
                                'I can speak about myself. <span class="ru-line">Могу рассказать о себе.</span>',
                                'I can read a short text. <span class="ru-line">Могу прочитать короткий текст.</span>',
                                'I can write a short email. <span class="ru-line">Могу написать короткое письмо.</span>',
                                'I remember English from my work with tourists. <span class="ru-line">Помню английский с работы с туристами.</span>'],
                          ['😃 easy', '🙂 OK', '🤔 difficult'])
                + rubric('c', 'Write 3–5 sentences about you. Mistakes are OK — your teacher wants to see what you can do.',
                         'Напишите 3–5 предложений о себе. Ошибки — это нормально: преподаватель хочет увидеть, что вы уже умеете.')
                + lines(ids, ['My name is … and I live in …', 'I work … / I worked with …', 'I want to learn English because …', 'In my free time I …', 'One more sentence…'])
                + send_box())

    return std({
        'id': 'irina', 'prefix': 'ir1', 'owner': 'irina', 'code': '1A', 'title': 'A Fresh Start', 'level': 'A1–A2', 'category': 'Work abroad · level check',
        'minutes': '75 min', 'grammar': 'Present simple: I work / she works · don\'t / doesn\'t · Do you…?', 'date': DATE,
        'gvp': {'g': "present simple for work and routines: I work, she works; don't / doesn't; Do you…? Does she…?", 'v': 'jobs and working abroad',
                'p': 'third person -s: works /s/, lives /z/, watches /ɪz/'},
        'eyebrow': 'IRIS SCHOOL · Ирина · урок 1A', 'tags': ['A1–A2', 'Level check', 'Work abroad', 'Present simple'],
        'lead': 'A fresh start with English! First, a quick check: what do you remember? Then meet Anna, a tour guide who wants a job abroad: '
                'listen to her interview, read a real-style job advert and write your first short email for a job.',
        'think': ('Why do you need English? Where do you want to work?', 'Зачем вам английский? Где вы хотите работать? Можно коротко.',
                  ['I need English for…', 'I want to work in…', 'For me, the most difficult thing is…']),
        'aims': ['check your level: what you already know', 'understand a short job interview', 'use 10 words about jobs and working abroad',
                 'talk about your work: I work / she works / Do you…?', 'read a job advert and write a short email'],
        'extra': [('level', 'Level check', 'what do you remember?', '15 min', level, 'start')],
        'listen': {'title': "Anna's interview", 'task': 'Anna has a video interview for a job. Listen once: what is the job?', 'task_ru': 'У Анны собеседование по видеосвязи. Что это за работа?',
                   'head': 'A video interview', 'names': {'f2': 'Kate', 'f': 'Anna'}, 'emoji': '💻',
                   'lines': [('f2', 'Hello, Anna! Thank you for your application. Can you tell me about yourself?'),
                             ('f', "Yes, of course. I'm from Kazan. I'm a tour guide. I work with tourists from Australia and Britain."),
                             ('f2', 'Great! What do you do every day?'),
                             ('f', 'I meet groups at the hotel, I show them the city and I answer a lot of questions!'),
                             ('f2', 'Do you speak English every day?'),
                             ('f', "Yes, I speak English at work. But I don't write in English very often. My emails are very short!"),
                             ('f2', "That's OK. In this job you write emails to guests and you check bookings."),
                             ('f', 'I understand. I want to improve my writing. Now I read a little in English every evening.'),
                             ('f2', 'Excellent. The job is at a hotel in Malta, and the working day starts at eight.'),
                             ('f', "That's fine. I get up early every day."),
                             ('f2', 'Good. We have a second interview next week. I will send you an email.')],
                   'gist': ('What is the job?', ['a job at a hotel abroad', 'a job at a school in Kazan', 'a job in a shop in Britain'], 0),
                   'details': [('Where is Anna from?', ['Kazan', 'Malta', 'Australia'], 0), ('Who does she work with?', ['tourists', 'children', 'doctors'], 0),
                               ('Does Anna write in English often?', ['No, not very often.', 'Yes, every day.', 'Yes, long emails.'], 0),
                               ('Where is the hotel?', ['in Malta', 'in Kazan', 'in Britain'], 0), ('When does the working day start?', ['at eight', 'at nine', 'at ten'], 0)],
                   'notes': [('Anna is a tour', ['guide'], '.'), ('In the new job you write', ['emails'], 'to guests.'),
                             ('Anna reads in English every', ['evening'], '.'), ('The second interview is next', ['week'], '.')]},
        'vocab': {'title': 'work abroad', 'theme': 'Jobs and working abroad', 'cards': [
            ('a job', 'work that you do for money', 'работа (место, должность)', 'I want a job abroad.', '💼'),
            ('abroad', 'in another country', 'за границей, за рубеж', 'She wants to work abroad.', '🌍'),
            ('to apply for', 'to ask for a job in writing', 'подавать заявку (на работу)', 'I want to apply for this job.', '📝'),
            ('a CV', 'a document about your education and work', 'резюме', 'Send your CV by email.', '📋'),
            ('an interview', 'a meeting where they ask you questions about the job', 'собеседование', 'The interview is on Monday.', '🤝'),
            ('a guest', 'a person who stays at a hotel', 'гость (отеля)', 'Our guests are from Australia.', '🏨'),
            ('a booking', 'a room or a table you ask for before you come', 'бронирование', 'I check the bookings every morning.', '📅'),
            ('to improve', 'to make something better', 'улучшать', 'I want to improve my English.', '🎯'),
            ('experience', 'what you know because you did it before', 'опыт', 'I have experience with tourists.', '⭐'),
            ('a skill', 'something you can do well', 'навык, умение', 'Writing is an important skill.', '💡')],
            'match': [('in another country →', 'abroad', ['abroad', 'a guest', 'a job'], ''), ('a document about your education and work →', 'a CV', ['a CV', 'a booking', 'a skill'], ''),
                      ('a person who stays at a hotel →', 'a guest', ['a guest', 'an interview', 'a job'], ''), ('to make something better →', 'to improve', ['to improve', 'to apply for', 'to check'], ''),
                      ('something you can do well →', 'a skill', ['a skill', 'experience', 'abroad'], '')],
            'gaps': [('I want to work', ['abroad'], '.'), ('The', ['interview'], 'is on Monday.'), ('I have', ['experience'], 'with tourists.'), ('I check the', ['bookings'], 'every morning.')]},
        'notice': ("Look at Anna's sentences. Look at the verbs.", 'Посмотрите на предложения Анны и на глаголы.',
                   ['I <mark>work</mark> with tourists.', 'The working day <mark>starts</mark> at eight.', "I <mark>don't write</mark> in English very often.", '<mark>Do</mark> you <mark>speak</mark> English every day?'],
                   [('I work, but the day starts. With he / she / it we add…', ['-s', '-ed', '-ing'], 0), ('«Я не пишу» = I ___ write.', ["don't", 'not', "doesn't"], 0),
                    ('A question starts with…', ['Do / Does', 'Are', 'Speak'], 0)]),
        'grammar': {'title': 'present simple', 'head': 'I work · She works · Do you…?',
                    'idea': '<b>Present simple</b> — то, что мы делаем <b>обычно</b>: работа, привычки, расписание. I / you / we / they <b>work</b>, '
                            'но he / she / it <b>works</b> (+ <b>-s</b>!). «Не» — <b>don\'t</b> / <b>doesn\'t</b> + глагол. Вопрос — <b>Do</b> / <b>Does</b> + кто + глагол?',
                    'choose': [('I, you, we, they', "work · don't work · Do you work?"), ('he, she, it', "works · doesn't work · Does she work?")],
                    'rows': [[('I', 'a'), ('work', 'd'), ('in a hotel.', 'b')], [('She', 'a'), ('works', 'd'), ('with tourists.', 'b')],
                             [('Do', 'c'), ('you', 'a'), ('speak', 'd'), ('English?', 'b')]],
                    'note': 'work → works · start → starts · watch → watches · study → studies · go → goes · have → has. После doesn\'t — без -s: she doesn\'t work.',
                    'examples': [('🏨', 'I work in a hotel.'), ('🧑‍💻', 'She answers emails every morning.'), ('📖', "I don't read much in English."), ('❓', 'Do you speak English at work?')],
                    'traps': [('She work in a hotel.', 'She works in a hotel.', 'he / she / it → +s.'), ("She doesn't speaks English.", "She doesn't speak English.", "После don't / doesn't — глагол без -s."),
                              ('You speak English?', 'Do you speak English?', 'В вопросе нужен Do / Does.')],
                    'ex1': ('Write the correct form.', 'Напишите правильную форму.', [('She', ['works'], 'in a hotel.', 'work'), ('I', ["don't read", 'do not read'], 'books in English.', '➖ read'),
                                                                                       ('', ['Do'], 'you write emails at work?', '❓'), ('He', ['gets'], 'up at seven.', 'get'),
                                                                                       ('My sister', ['studies'], 'German.', 'study'), ('Anna', ["doesn't write", 'does not write'], 'long emails.', '➖ write')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['work', 'I', 'with tourists.'], 'I work with tourists.'), (['Does', 'she', 'speak', 'English?'], 'Does she speak English?'),
                                                                               (["don't", 'We', 'work', 'on Sundays.'], "We don't work on Sundays.")])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': 'a job advert', 'task': 'Anna finds this advert. Read it. Is it a good job for her?', 'task_ru': 'Анна нашла объявление. Прочитайте: подходит ли ей эта работа?',
                  'head': 'Job: Hotel Receptionist in Malta', 'small': 'a job advert · about 100 words', 'text': [
                      'The Sunrise Hotel in Malta is looking for a receptionist. Start: March.',
                      'You meet guests, answer the phone and check bookings. You write short emails to guests in English. '
                      'The working day starts at 8 a.m. and finishes at 4 p.m. You work five days a week.',
                      'You need: good spoken English, basic written English and experience with tourists. Russian is a plus — many of our guests come from Russia.',
                      'We give you: a room near the hotel, free lunch and an English lesson every week.',
                      'To apply, send your CV and a short email about yourself.'],
                  'tf': [('The job is at a hotel.', True), ('The working day starts at 9 a.m.', False), ('You work five days a week.', True),
                         ('You need perfect written English.', False), ('The hotel gives you English lessons.', True)],
                  'gaps': ('Find the verbs in the advert.', 'Найдите глаголы в объявлении.', [('You', ['meet'], 'guests.', ''), ('The working day', ['starts'], 'at 8 a.m.', 'start'),
                                                                                         ('Many of our guests', ['come'], 'from Russia.', 'come')])},
        'mix': {'title': "Anna's email", 'task': "Anna's first email has mistakes. Correct them.", 'task_ru': 'В первом письме Анны ошибки. Исправьте.',
                'items': [('I works with tourists. →', ['I work with tourists.']), ('She speak English very well. →', ['She speaks English very well.']),
                          ("I doesn't like long emails. →", ["I don't like long emails.", 'I do not like long emails.']), ('You work on Sundays? →', ['Do you work on Sundays?'])]},
        'auction': [('I work with tourists.', True, ''), ('She work in a hotel.', False, 'She works in a hotel.'), ('Do you speak English?', True, ''),
                    ("He don't write emails.", False, "He doesn't write emails."), ('The day starts at eight.', True, ''), ('Does she speaks English?', False, 'Does she speak English?'),
                    ("I don't read much.", True, ''), ('You live in Kazan?', False, 'Do you live in Kazan?')],
        'pron': {'title': 'the -s sound', 'task': 'He / she works — listen to the end of the verb. Press 🔊 and repeat.', 'task_ru': 'Слушайте окончание глагола: /s/, /z/ или /ɪz/.',
                 'list': [('works', 'work<u>s</u> /s/'), ('lives', 'live<u>s</u> /z/'), ('watches', 'watch<u>es</u> /ɪz/'), ('She works in a hotel.', 'she <u>WORKS</u> in a ho<u>TEL</u>')],
                 'pick': [('works', 'works', ['works', 'work', 'worked']), ('lives', 'lives', ['lives', 'leaves', 'live']), ('watches', 'watches', ['watches', 'watch', 'washes'])]},
        'speaking': {'title': 'you and your work', 'questions': ['Where are you from?', 'What do you do?', 'Do you speak English at work?', 'What do you do every day?',
                                                                  'Why do you want to work abroad?', 'What skill do you want to improve?'],
                     'phrases': ["I'm from…", 'I work as a… / I work in…', 'Every day I…', 'I want to work abroad because…'],
                     'task': ('A short job interview.', 'Короткое собеседование.')},
        'task': {'task': 'A short job interview! Your teacher is the hotel manager. Answer her questions about you, your work and your English. Then ask her two questions about the job.',
                 'task_ru': 'Преподаватель — менеджер отеля. Ответьте на вопросы о себе, работе и английском. Потом задайте два вопроса о работе.',
                 'plan': ["I'm from … and I live in …", 'I work … / I worked with …', 'Every day I …', 'I want to work abroad because …', 'My question: Do you …? / What time …?'],
                 'report': ["I'm from…", 'I have experience with…', 'I want to improve my…', 'What time does the working day start?']},
        'writing': {'title': 'my first job email', 'task': 'Write a short email to the Sunrise Hotel: 5 sentences. Use the plan — it is easier than it looks!',
                    'task_ru': 'Короткое письмо в отель — 5 предложений по плану. Это проще, чем кажется!',
                    'example': "Dear Ms Brown, My name is Anna and I'm from Kazan. I work as a tour guide. I speak English every day at work. "
                               'I want to work abroad because I love meeting people. Best wishes, Anna',
                    'placeholders': ['Dear Ms Brown,', "My name is … and I'm from …", 'I work as … / I have experience with …', 'I want to work abroad because …', 'Best wishes, …']},
        'reflect': ['Today I learned…', 'Easy for me: … · Difficult for me: …', 'This week I will read or write in English: …'],
        'cans': [('I can understand a short job interview', 'понять короткое собеседование'), ('I can use 10 words about jobs and working abroad', 'использовать 10 слов о работе за границей'),
                 ('I can talk about my work: I work / she works', 'рассказать о своей работе'), ('I can read a job advert and write a short email', 'прочитать объявление и написать короткое письмо')],
        'hw': {'words_select': [('in another country →', 'abroad', ['abroad', 'a booking', 'a guest'], ''), ('a meeting with questions about the job →', 'an interview', ['an interview', 'a CV', 'a skill'], ''),
                                ('what you know because you did it before →', 'experience', ['experience', 'a job', 'to improve'], '')],
               'listen': [('abroad', 'abroad', ['abroad', 'a road', 'aboard']), ('a guest', 'a guest', ['a guest', 'a gift', 'a ghost']), ('improve', 'improve', ['improve', 'approve', 'prove'])],
               'words_gaps': [('I want to', ['apply'], 'for this job.'), ('Send your', ['CV'], 'by email.'), ('Writing is an important', ['skill'], '.')],
               'gaps': ('Present simple: write the correct form.', 'Напишите правильную форму.', [('Anna', ['lives'], 'in Kazan.', 'live'), ('The hotel', ['needs'], 'a receptionist.', 'need'),
                                                                                                   ('I', ["don't work", 'do not work'], 'on Sundays.', '➖ work'), ('', ['Does'], 'she speak English?', '❓'),
                                                                                                   ('He', ['watches'], 'films in English.', 'watch')]),
               'fix': [('She speak English. →', ['She speaks English.']), ("I doesn't like emails. →", ["I don't like emails.", 'I do not like emails.']), ('Do she work abroad? →', ['Does she work abroad?'])],
               'order': [(['works', 'Anna', 'with tourists.'], 'Anna works with tourists.'), (['Do', 'you', 'check', 'bookings?'], 'Do you check bookings?')]},
        'case': {'bad': [('She work in a hotel.', 'She works in a hotel.'), ("He don't write emails.", "He doesn't write emails."), ('You live in Kazan?', 'Do you live in Kazan?')],
                 'ok': ['I work with tourists.', 'She speaks English every day.', "I don't write long emails.", 'Do you want to work abroad?']},
    })


def alexey():
    return std({
        'id': 'alexey', 'prefix': 'al1', 'owner': 'alexey', 'code': '1A', 'title': 'Nice to Meet You', 'level': 'A1', 'category': 'Work · first conversations',
        'minutes': '75 min', 'grammar': "The verb to be: I'm / you're / he's · Are you…? · I'm not", 'date': DATE,
        'gvp': {'g': "the verb to be: I'm, you're, he's; negatives (I'm not, isn't, aren't); questions and short answers (Are you…? Yes, I am.)",
                'v': 'meeting colleagues: jobs, teams, the office', 'p': "short forms: I'm /aɪm/, he's, she's, you're"},
        'eyebrow': 'IRIS SCHOOL · Алексей · урок 1A', 'tags': ['A1', 'Speaking', 'Meeting colleagues', 'to be'],
        'lead': 'Your first English for work: say hello, say who you are and ask simple questions. '
                'Meet Alex and Emma on a training day, read a team page — and have your first coffee-break conversation in English.',
        'think': ('Where do you need English at work?', 'Где вам нужен английский на работе? Можно по-русски — это просто разминка.',
                  ['At work I need English for…', 'I want to speak with…', 'From school I remember…']),
        'warm': ('Quick check: what do you remember from school?', 'Проверим, что помнится со школы. Выберите лучший ответ.', [
            ('Hello! How are you?', ["I'm fine, thanks.", "I'm thirty.", 'My name is Alex.'], 0), ("What's your name?", ['My name is Alexey.', "I'm fine.", "I'm from Russia."], 0),
            ('Where are you from?', ["I'm from Russia.", "I'm a manager.", 'Yes, I am.'], 0), ('What do you do?', ["I'm a manager.", 'I do sport.', "I'm good."], 0),
            ('Nice to meet you!', ['Nice to meet you too!', 'Yes, please.', "I'm sorry."], 0), ('Are you busy?', ['Yes, I am.', 'Yes, I do.', 'Yes, I is.'], 0)]),
        'aims': ['say hello and introduce yourself', 'understand a short conversation at work', 'use 10 words about work and colleagues',
                 "use the verb to be: I'm, he's, Are you…?", 'have your first small talk in English'],
        'listen': {'title': 'a training day', 'task': 'Alex meets new people at a training day. Listen once: where are they?', 'task_ru': 'Алекс знакомится с людьми. Где они?',
                   'head': 'Coffee break', 'names': {'f2': 'Emma', 'm': 'Alex', 'm2': 'Raj'}, 'emoji': '☕',
                   'lines': [('f2', "Hi! I'm Emma. Nice to meet you."), ('m', "Hi, Emma! I'm Alex. Nice to meet you too."),
                             ('f2', 'Where are you from, Alex?'), ('m', "I'm from Russia, from Samara. And you?"),
                             ('f2', "I'm from Manchester, in England. Are you an engineer?"), ('m', "No, I'm not. I'm a manager. I'm in the sales team."),
                             ('f2', "Oh, nice! I'm an engineer. My office is in London."), ('m', 'Is this your first training day?'),
                             ('f2', "Yes, it is! I'm a bit nervous."), ('m', "Don't worry. The people here are very friendly."),
                             ('f2', "Yes, they are. Oh, and this is Raj. He's my colleague. He's from India."),
                             ('m2', 'Hello! Nice to meet you, Alex.'), ('m', 'Nice to meet you, Raj!')],
                   'gist': ('Where are Alex and Emma?', ['at a training day at work', 'on holiday', 'at school'], 0),
                   'details': [('Where is Alex from?', ['Russia', 'England', 'India'], 0), ("What is Alex's job?", ['a manager', 'an engineer', 'a teacher'], 0),
                               ('Where is Emma from?', ['Manchester', 'Samara', 'India'], 0), ('Is Emma nervous?', ['Yes, a bit.', 'No, she isn\'t.', 'She is angry.'], 0),
                               ('Who is Raj?', ["Emma's colleague", "Alex's brother", 'a teacher'], 0)],
                   'notes': [('Alex is from', ['Samara'], '.'), ('Alex is in the', ['sales'], 'team.'), ('Emma is an', ['engineer'], '.'), ('Raj is from', ['India'], '.')]},
        'vocab': {'title': 'people at work', 'theme': 'Meeting colleagues', 'cards': [
            ('Nice to meet you.', 'what you say when you meet a new person', 'Приятно познакомиться.', 'Hi, I\'m Alex. Nice to meet you.', '🤝'),
            ('a manager', 'a person who leads a team', 'менеджер, руководитель', "I'm a manager.", '👨‍💼'),
            ('an engineer', 'a person who designs or builds things', 'инженер', "She's an engineer.", '🔧'),
            ('a colleague', 'a person you work with', 'коллега', "Raj is Emma's colleague.", '👥'),
            ('a team', 'a group of people who work together', 'команда', "I'm in the sales team.", '🙋'),
            ('an office', 'a room or building where people work', 'офис', 'My office is in London.', '🏢'),
            ('a company', 'a business: people make or sell things', 'компания, фирма', 'Our company is big.', '🏙️'),
            ('friendly', 'nice and kind to people', 'дружелюбный', 'The people here are friendly.', '🙂'),
            ('busy', 'with a lot of work', 'занятой', "I'm very busy today.", '⏰'),
            ('nervous', 'a bit afraid', 'взволнованный, нервничает', "I'm a bit nervous.", '🤔')],
            'match': [('a person you work with →', 'a colleague', ['a colleague', 'a company', 'an office'], ''), ('a person who leads a team →', 'a manager', ['a manager', 'an engineer', 'a team'], ''),
                      ('with a lot of work →', 'busy', ['busy', 'friendly', 'nervous'], ''), ('a room or building where people work →', 'an office', ['an office', 'a team', 'a company'], ''),
                      ('nice and kind to people →', 'friendly', ['friendly', 'busy', 'nervous'], '')],
            'gaps': [("I'm in the sales", ['team'], '.'), ('My', ['office'], 'is in Moscow.'), ("I'm a bit", ['nervous'], '.'), ("Raj is Emma's", ['colleague'], '.')]},
        'notice': ('Look at the sentences from the conversation.', 'Посмотрите на фразы из разговора.',
                   ["<mark>I'm</mark> from Russia.", '<mark>Are</mark> you an engineer?', "No, I<mark>'m not</mark>.", "He<mark>'s</mark> my colleague."],
                   [("I'm = I …", ['am', 'is', 'are'], 0), ("He's = he …", ['is', 'am', 'are'], 0), ('A question:', ['Are you…?', 'You are…?', 'Do you are…?'], 0)]),
        'grammar': {'title': 'the verb to be', 'head': "I'm a manager · Are you…?",
                    'idea': 'В русском мы говорим «Я менеджер» — без глагола. В английском так нельзя: нужен <b>to be</b>. '
                            "I <b>am</b> (I'm) · you / we / they <b>are</b> (you're) · he / she / it <b>is</b> (he's). "
                            "«Не» — <b>not</b>: I'm not, he isn't, they aren't. Вопрос — глагол вперёд: <b>Are</b> you…? <b>Is</b> he…?",
                    'choose': [('I', "am → I'm · I'm not · Am I…?"), ('you, we, they', "are → you're · we aren't · Are you…?"), ('he, she, it', "is → he's · she isn't · Is it…?")],
                    'rows': [[('I', 'a'), ("'m", 'd'), ('a manager.', 'b')], [('She', 'a'), ("'s", 'd'), ('from London.', 'b')], [('Are', 'd'), ('you', 'a'), ('an engineer?', 'b')]],
                    'note': "Короткие ответы: Yes, I am. / No, I'm not. · Yes, he is. / No, he isn't. Перед профессией — a / an: a manager, an engineer.",
                    'examples': [('👨‍💼', "I'm a manager."), ('🔧', "She's an engineer."), ('🤝', 'Are you from Russia? Yes, I am.'), ('🏢', "We aren't in the office today.")],
                    'traps': [('I manager.', "I'm a manager.", 'Нужны am и a.'), ('He are from India.', "He's from India.", 'he / she / it → is.'),
                              ('You are engineer?', 'Are you an engineer?', 'В вопросе: Are + you.')],
                    'ex1': ('Write am, is or are.', 'Напишите am, is или are.', [('I', ['am', "'m"], 'from Samara.', 'be'), ('Emma', ['is', "'s"], 'an engineer.', 'be'),
                                                                                  ('', ['Are'], 'you a manager?', '❓'), ('They', ['are', "'re"], 'my colleagues.', 'be'),
                                                                                  ('No, I', ["'m not", 'am not'], '.', '➖'), ('Raj', ["isn't", 'is not'], 'from England.', '➖')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['am', 'I', 'a manager.'], 'I am a manager.'), (['Are', 'you', 'from Russia?'], 'Are you from Russia?'),
                                                                               (['is', 'He', 'my colleague.'], 'He is my colleague.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': 'meet the team', 'task': "Read the team page on a company website. Who isn't a person? 😄", 'task_ru': 'Страница команды на сайте компании. Кто здесь не человек?',
                  'head': 'Our Team: the Sales Department', 'small': 'a team page · about 90 words', 'text': [
                      "Hi! I'm Olga. I'm the head of the sales team. I'm from Kazan, but my office is in Moscow. I'm very busy, but I'm always happy to help.",
                      "This is Max. He's a manager. He's 28 and he's from Minsk. He's very friendly.",
                      "Meet Lisa and Tom. They're engineers from Toronto, in Canada. They aren't in our office — they're online every day.",
                      "And this is Bella. She isn't a manager. She's our office dog!"],
                  'tf': [('Olga is from Moscow.', False), ('Max is a manager.', True), ('Lisa and Tom are from Canada.', True), ('Lisa and Tom are in the office.', False), ('Bella is a dog.', True)],
                  'gaps': ('Find the verb to be in the text.', 'Найдите в тексте глагол to be.', [('Max', ['is', "'s"], 'very friendly.', 'be'), ('They', ['are', "'re"], 'engineers.', 'be'),
                                                                                                ('Bella', ["isn't", 'is not'], 'a manager.', '➖ be')])},
        'extra': [('meet', 'Speaking', 'coffee break role-play', '10 min', lambda ids:
                   rubric('a', 'Coffee break! You meet a new colleague (your teacher). Use your card.', 'Кофе-брейк: вы знакомитесь с новой коллегой (преподаватель). Используйте карточку.')
                   + roleplay(('You', ['Say hello and your name.', 'Say where you are from.', 'Say your job and your team.', 'Ask two questions: Where…? Are you…?']),
                              ('Your teacher', ['A new colleague from another office.', 'Answers your questions.', 'Asks you questions too.']))
                   + phrases(["Hi, I'm…", 'Nice to meet you.', "I'm from…", "I'm a … in the … team.", 'Where are you from?', 'Are you a manager?'])
                   + rubric('b', "Now ask your teacher. Write her answers.", 'Теперь спросите преподавателя и запишите её ответы.')
                   + survey(ids, ["What's your name?", 'Where are you from?', "What's your job?", 'Are you busy this week?']))],
        'mix': {'title': "Alex's notes", 'task': "Alex's notes about new colleagues have mistakes. Correct them.", 'task_ru': 'В заметках Алекса ошибки. Исправьте.',
                'items': [('Emma are an engineer. →', ['Emma is an engineer.', "Emma's an engineer."]), ('Raj from India. →', ['Raj is from India.', "Raj's from India."]),
                          ('I not nervous. →', ["I'm not nervous.", 'I am not nervous.']), ('You are from Samara? →', ['Are you from Samara?'])]},
        'auction': [("I'm a manager.", True, ''), ('She are an engineer.', False, "She's an engineer."), ('Are you from Russia?', True, ''), ('I from Samara.', False, "I'm from Samara."),
                    ("He isn't busy.", True, ''), ('You are engineer?', False, 'Are you an engineer?'), ("We're in the sales team.", True, ''), ('Is they friendly?', False, 'Are they friendly?')],
        'pron': {'title': 'short forms', 'task': "In speaking we use short forms. Press 🔊 and repeat.", 'task_ru': 'В речи говорим коротко. Слушайте и повторяйте.',
                 'list': [("I am → I'm", "I am → <u>I'm</u> /aɪm/"), ("he is → he's", "he is → <u>he's</u> /hiːz/"), ("you are → you're", "you are → <u>you're</u>"),
                          ('Nice to meet you.', 'nice to <u>MEET</u> you')],
                 'pick': [("I'm a manager.", "I'm a manager.", ["I'm a manager.", 'I manager.', "He's a manager."]),
                          ("She's busy.", "She's busy.", ["She's busy.", "He's busy.", 'She busy.']), ('a colleague', 'a colleague', ['a colleague', 'a college', 'a company'])]},
        'speaking': {'title': 'about you', 'questions': ["What's your name?", 'Where are you from?', "What's your job?", 'Is your office big?', 'Are you busy at work?',
                                                         'Is your team friendly?'],
                     'phrases': ["My name's…", "I'm from…", "I'm a… / I'm in the … team.", "Yes, I am. / No, I'm not."],
                     'task': ('Introduce yourself and a colleague.', 'Расскажите о себе и о коллеге.')},
        'task': {'task': "Introduce yourself to a new colleague: name, city, job, team and one more fact. Then talk about a colleague or a friend: He's… / She's…",
                 'task_ru': 'Представьтесь новому коллеге: имя, город, работа, команда и ещё один факт. Потом расскажите о коллеге или друге.',
                 'plan': ["My name's …", "I'm from …", "I'm a … in the … team.", "My colleague … is … . He's / She's …", 'Question: Are you …? / Where are you from?'],
                 'report': ["Hi, I'm…", 'Nice to meet you!', 'This is my colleague…', 'Are you…?']},
        'writing': {'title': 'my profile', 'task': 'Write your profile for the team page: 5 short sentences.', 'task_ru': 'Ваш профиль для страницы команды — 5 коротких предложений.',
                    'example': "Hi! I'm Alex. I'm from Samara. I'm a manager in the sales team. I'm busy, but I'm friendly. My colleague Igor is very funny!",
                    'placeholders': ["Hi! I'm …", "I'm from …", "I'm a … / I'm in the … team.", "I'm … (busy / friendly / …)", 'My colleague … is …']},
        'cans': [('I can say hello and introduce myself', 'поздороваться и представиться'), ('I can understand a short conversation at work', 'понять короткий разговор на работе'),
                 ("I can use am / is / are", 'использовать am / is / are'), ('I can ask: Where are you from? Are you…?', 'задать простые вопросы')],
        'hw': {'words_select': [('a group of people who work together →', 'a team', ['a team', 'an office', 'a manager'], ''), ('a person who designs or builds things →', 'an engineer', ['an engineer', 'a colleague', 'a company'], ''),
                                ('a bit afraid →', 'nervous', ['nervous', 'busy', 'friendly'], '')],
               'listen': [('a colleague', 'a colleague', ['a colleague', 'a college', 'a company']), ('busy', 'busy', ['busy', 'bus', 'boss']), ('an office', 'an office', ['an office', 'a coffee', 'an officer'])],
               'words_gaps': [('Nice to', ['meet'], 'you.'), ('Our', ['company'], 'is big.'), ("I'm very", ['busy'], 'today.')],
               'gaps': ('Complete with am, is or are.', 'Вставьте am, is или are.', [('I', ['am', "'m"], 'a manager.', 'be'), ('My boss', ['is', "'s"], 'from Kazan.', 'be'),
                                                                                       ('', ['Are'], 'you busy?', '❓'), ('We', ['are', "'re"], 'in the sales team.', 'be'), ('She', ["isn't", 'is not'], 'nervous.', '➖')]),
               'fix': [('I engineer. →', ["I'm an engineer.", 'I am an engineer.']), ('He are my colleague. →', ["He's my colleague.", 'He is my colleague.']), ('You are from Samara? →', ['Are you from Samara?'])],
               'order': [(['is', 'She', 'a manager.'], 'She is a manager.'), (['Are', 'you', 'busy?'], 'Are you busy?')]},
        'case': {'bad': [('She are an engineer.', "She's an engineer."), ('I from Samara.', "I'm from Samara."), ('You are engineer?', 'Are you an engineer?')],
                 'ok': ["I'm a manager.", 'Nice to meet you.', "He's my colleague.", 'Are you from Russia?']},
    })


def build():
    return [irina(), alexey()]
