"""Алина — первый урок (новая ученица, декабрь 2026), по образцу первых уроков Ирины и Алексея (kit.std).

Алина — тренер, работает с детьми. Английский учила около года; уровень ещё не проверяли (ориентир — A2).
Первый урок спокойный: без оценок и таймеров, «ошибка — это нормально», много выбора и опоры на русском.
Тема — её работа: тренер даёт детям команды. Грамматика — повелительное наклонение и Let's…
(Run! · Don't stop! · Let's play!), на проверке уровня — вопросы от A1 до B1.
Сюжет: первый день нового помощника тренера в детском спортклубе → памятка клуба для тренеров →
ролевая игра: Алина проводит разминку на английском, преподаватель — «ребёнок»."""
from flex import *

DATE = '2026-12-10'


def alina():
    level_check = [
        ('My name ___ Alina.', ['is', 'am', 'are'], 0), ('___ you a coach?', ['Are', 'Is', 'Do'], 0),
        ('The children ___ football on Saturdays.', ['play', 'plays', 'playing'], 0), ('She ___ like cold weather.', ["doesn't", "don't", 'not'], 0),
        ('There ___ ten children in my group.', ['are', 'is', 'be'], 0), ('Look! They ___ now.', ['are running', 'run', 'runs'], 0),
        ('Last week we ___ a match.', ['won', 'win', 'winned'], 0), ('My group is ___ than your group.', ['bigger', 'more big', 'biggest'], 0),
        ("Tomorrow I'm ___ visit my parents.", ['going to', 'will', 'go to'], 0), ('You ___ wear sports shoes in the gym.', ['must', 'must to', 'musts'], 0),
        ('Have you ever ___ to London?', ['been', 'went', 'go'], 0), ('If it rains, we ___ train inside.', ['will', 'would', 'are'], 0)]

    def level(ids):
        return (rubric('a', 'A quick check: 12 questions from easy to difficult. There are no marks today. If you don\'t know — just skip it!',
                       'Быстрая проверка: 12 вопросов от простого к сложному. Оценок нет. Не знаете — просто пропустите, это тоже полезная информация.')
                + deck('Level check · Проверка уровня', [mc('an1-lc%d' % (i + 1), q, o, k) for i, (q, o, k) in enumerate(level_check)])
                + rubric('b', 'How do you feel about English? Be honest — there are no wrong answers.', 'Как вам с английским? Честно — здесь нет неправильных ответов.')
                + opinion(ids, ['I understand when people speak English. <span class="ru-line">Понимаю на слух.</span>',
                                'I can speak about myself. <span class="ru-line">Могу рассказать о себе.</span>',
                                'I can read a short text. <span class="ru-line">Могу прочитать короткий текст.</span>',
                                'I can write a short message. <span class="ru-line">Могу написать короткое сообщение.</span>',
                                'I feel relaxed when I speak English. <span class="ru-line">Мне спокойно, когда я говорю по-английски.</span>'],
                          ['😃 yes', '🙂 a little', '🤔 not yet'])
                + rubric('c', 'Write 3–5 sentences about you. Mistakes are welcome — your teacher wants to see what you can already do.',
                         'Напишите 3–5 предложений о себе. Ошибки — это нормально: преподаватель хочет увидеть, что вы уже умеете.')
                + lines(ids, ['My name is … and I live in …', 'I work as a coach. I work with …', 'I want to learn English because …', 'In my free time I …', 'One more sentence…'])
                + send_box())

    return std({
        'id': 'alina-2', 'prefix': 'an1', 'owner': 'alina-2', 'code': '1A', 'title': "Let's Play!", 'level': 'A2', 'category': 'Coaching children · level check',
        'minutes': '75 min', 'grammar': "Instructions: Run! · Don't stop! · Let's play! · Be careful!", 'date': DATE,
        'gvp': {'g': "the imperative for instructions: Run! Don't run! Be careful! Let's… / Let's not…; please", 'v': 'coaching children: training and sport',
                'p': 'friendly intonation in short instructions and praise'},
        'eyebrow': 'IRIS SCHOOL · Алина · урок 1A', 'tags': ['A2', 'Level check', 'Coaching', 'Instructions'],
        'lead': "Welcome! Today there are no marks and no stress — mistakes are part of training, in sport and in English. "
                "First, a quick check: what do you already know? Then meet Mia, a coach at a children's sports club, on her new helper's first day. "
                "You learn how coaches give instructions in English — «Run!», «Don't stop!», «Let's play!» — and at the end you are the coach!",
        'think': ('Tell us about your work. Who do you train? What do the children like doing?', 'Расскажите о своей работе: кого вы тренируете? Что любят делать дети? Можно коротко и с ошибками.',
                  ['I work as a coach. I train…', 'The children are … years old.', 'They love…']),
        'aims': ['check your level: what you already know', 'understand a coach talking to a new helper', 'use 10 words about training and sport',
                 "give instructions: Run! · Don't stop! · Let's play!", 'read a short club guide and write a message to parents'],
        'extra': [('level', 'Level check', 'what do you already know?', '15 min', level, 'start')],
        'listen': {'title': "Tom's first day", 'task': "Tom is a new helper at a children's sports club. Mia, the coach, talks to him before training. Listen once: how does Tom feel?",
                   'task_ru': 'Том — новый помощник в детском спортклубе. Тренер Мия говорит с ним перед тренировкой. Как себя чувствует Том?',
                   'head': 'Before training', 'names': {'f': 'Mia', 'm': 'Tom'}, 'emoji': '⚽',
                   'lines': [('f', "Hi, Tom! Welcome to the club. Are you ready for your first training?"),
                             ('m', "Hi, Mia. I'm a bit nervous, to be honest. What if I make a mistake?"),
                             ('f', "Don't worry. Everybody makes mistakes — the children, me, everybody. That's how we learn."),
                             ('m', 'OK. So what do we do first?'),
                             ('f', "First, we start with a warm-up. Take the children to the big field. Let's run two easy laps together."),
                             ('m', 'And then?'),
                             ('f', "Then we stretch for five minutes. Speak slowly and show the exercises. Don't shout — use the whistle."),
                             ('m', 'What about the game?'),
                             ('f', "After the warm-up, let's play a short match. Make two teams of six. And remember: encourage them. Say «Good job!» and «Well done!» a lot."),
                             ('m', 'And if a child is sad?'),
                             ('f', "Be kind and patient. Sit with them for a minute. Then say: «Let's try again!» Children love a second chance."),
                             ('m', "Thank you, Mia. I feel better now. Let's go!")],
                   'gist': ('How does Tom feel at the start?', ['a bit nervous', 'very angry', 'tired and bored'], 0),
                   'details': [('Where do they start the warm-up?', ['on the big field', 'in the changing room', 'in the swimming pool'], 0),
                               ('How long do they stretch?', ['five minutes', 'two minutes', 'ten minutes'], 0),
                               ('What does Mia say about shouting?', ["Don't shout — use the whistle.", 'Shout loudly so they hear you.', 'Let the children shout.'], 0),
                               ('How many children are in each team?', ['six', 'five', 'ten'], 0),
                               ('What does Mia do when a child is sad?', ['She sits with the child for a minute.', 'She sends the child home.', 'She stops the training.'], 0)],
                   'notes': [('Everybody makes', ['mistakes'], '— that\'s how we learn.'), ("Let's run two easy", ['laps'], 'together.'),
                             ('Say «Good job!» and «Well', ['done'], '!» a lot.'), ('Children love a second', ['chance'], '.')]},
        'vocab': {'title': 'training and sport', 'theme': 'Coaching children', 'cards': [
            ('a coach', 'a person who trains a team or a player', 'тренер', 'Our coach is very patient.', '🧢'),
            ('a warm-up', 'easy exercises before sport', 'разминка', 'We always start with a warm-up.', '🔥'),
            ('to stretch', 'to make your arms and legs long to prepare your body', 'растягиваться, делать растяжку', "Let's stretch for five minutes.", '🤸'),
            ('a whistle', 'a small thing you blow to make a loud sound', 'свисток', 'The coach blows the whistle.', '📯'),
            ('a team', 'a group of people who play together', 'команда', 'Make two teams of six.', '👫'),
            ('a match', 'a game between two teams', 'матч, игра', 'We have a match on Saturday.', '🏆'),
            ('to practise', 'to do something again and again to get better', 'тренироваться, отрабатывать', 'They practise every Tuesday.', '🔁'),
            ('to encourage', 'to give someone confidence: «You can do it!»', 'подбадривать, поддерживать', 'Good coaches encourage children.', '📣'),
            ('a mistake', 'something that is not correct', 'ошибка', 'Mistakes help us learn.', '✏️'),
            ('patient', 'calm when something takes a long time', 'терпеливый', 'Be patient with new players.', '🧘')],
            'match': [('a person who trains a team →', 'a coach', ['a coach', 'a match', 'a whistle'], ''), ('easy exercises before sport →', 'a warm-up', ['a warm-up', 'a team', 'a mistake'], ''),
                      ('a game between two teams →', 'a match', ['a match', 'a coach', 'a warm-up'], ''), ('to give someone confidence →', 'to encourage', ['to encourage', 'to stretch', 'to practise'], ''),
                      ('calm when something takes a long time →', 'patient', ['patient', 'nervous', 'tired'], '')],
            'gaps': [('We always start with a', ['warm-up', 'warm up'], '.'), ('The coach blows the', ['whistle'], '.'), ('We have a', ['match'], 'on Saturday.'),
                     ('Good coaches', ['encourage'], 'children.')]},
        'notice': ("Look at Mia's instructions. Look at the first word.", 'Посмотрите на команды Мии: с какого слова они начинаются?',
                   ['<mark>Take</mark> the children to the big field.', '<mark>Speak</mark> slowly and show the exercises.', "<mark>Don't shout</mark> — use the whistle.",
                    "<mark>Let's run</mark> two easy laps together.", '<mark>Be</mark> kind and patient.'],
                   [('An instruction starts with…', ['a verb', '«I» or «you»', '«to»'], 0), ('«Не кричите!» = ___ shout!', ["Don't", 'Not', 'No'], 0),
                    ("«Let's run» means…", ['we all run together', 'you run alone', 'they run'], 0)]),
        'grammar': {'title': 'instructions', 'head': "Run! · Don't stop! · Let's play!",
                    'idea': 'Команда в английском — это просто <b>глагол</b> без «you»: <b>Run!</b> <b>Stop!</b> <b>Listen!</b> '
                            '«Не делай» — <b>Don\'t</b> + глагол: <b>Don\'t run!</b> «Давайте вместе» — <b>Let\'s</b> + глагол: <b>Let\'s play!</b> '
                            'С прилагательным — <b>Be</b>: <b>Be careful!</b> <b>Don\'t be afraid!</b> Слово <b>please</b> делает команду мягче.',
                    'choose': [('Делай!', 'Run! · Stretch! · Listen to me!'), ('Не делай!', "Don't run! · Don't shout!"), ('Давайте вместе!', "Let's play! · Let's try again!"),
                               ('Будь…!', "Be careful! · Don't be afraid!")],
                    'rows': [[('Run', 'd'), ('to the end of the field.', 'b')], [("Don't", 'c'), ('stop', 'd'), ('now!', 'b')],
                             [("Let's", 'c'), ('play', 'd'), ('a game.', 'b')]],
                    'note': "Let's = let us. Пишется с апострофом: Let's, а не Lets. · «Давайте не будем» — Let's not: Let's not hurry. · Please можно поставить в начало или в конец: Please sit down. / Sit down, please.",
                    'examples': [('🏃', 'Run two laps, please.'), ('✋', "Don't touch the ball with your hands!"), ('⚽', "Let's play a short match."), ('🧡', "Don't be afraid — try again!")],
                    'traps': [("You don't run!", "Don't run!", 'В команде не нужно «you».'), ('No shout!', "Don't shout!", "«Не делай» — Don't + глагол."),
                              ('Lets play!', "Let's play!", "Let's — с апострофом.")],
                    'ex1': ('Write the instruction.', 'Напишите команду.', [('', ['Run'], 'to the goal!', 'run ✅'), ('', ["Don't stop", 'Do not stop'], 'now!', 'stop ❌'),
                                                                              ('', ["Let's"], 'play a game!', 'вместе'), ('', ['Be'], 'careful!', 'careful'),
                                                                              ('', ["Don't be", 'Do not be'], 'afraid!', 'afraid ❌'), ('', ['Listen'], 'to me, please.', 'listen ✅')]),
                    'ex2': ('Put the words in order.', 'Соберите команды.', [(["Let's", 'start', 'with a warm-up.'], "Let's start with a warm-up."),
                                                                           (["Don't", 'shout', 'at the children.'], "Don't shout at the children."),
                                                                           (['Make', 'two teams', 'of six.'], 'Make two teams of six.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': 'the club guide', 'task': 'Tom gets a short guide for new coaches. Read it. Which tip do you like most?',
                  'task_ru': 'Том получил памятку для новых тренеров. Какой совет вам нравится больше всего?',
                  'head': 'Little Stars Sports Club: 6 Tips for New Coaches', 'small': 'a club guide · about 120 words', 'text': [
                      '1. Smile and say hello to every child. Learn their names in the first week.',
                      "2. Start every training with a warm-up. Don't start with difficult exercises.",
                      '3. Keep instructions short: «Run!», «Pass the ball!», «Stop!». Show the exercise first — children learn with their eyes.',
                      "4. Encourage, don't criticise. Say «Good try!» after a mistake. A mistake is a step, not a problem.",
                      "5. Be patient. Some children learn fast, some learn slowly. Everybody is welcome here.",
                      "6. Finish with a game and a team cheer: «One, two, three — Little Stars!» Let's make every training fun!"],
                  'tf': [('Coaches learn the children\'s names in the first week.', True), ('Training starts with difficult exercises.', False),
                         ('Coaches show the exercise before the children do it.', True), ('After a mistake, the coach says «Good try!».', True),
                         ('Training finishes with a test.', False)],
                  'gaps': ('Find the instructions in the guide.', 'Найдите команды в памятке.', [('', ['Smile'], 'and say hello to every child.', ''),
                                                                                                ('', ["Don't start"], 'with difficult exercises.', ''),
                                                                                                ('', ["Let's make"], 'every training fun!', '')])},
        'mix': {'title': "Tom's notes", 'task': "Tom wrote his instructions for tomorrow. He made some mistakes — that's OK! Help him.", 'task_ru': 'Том записал команды на завтра. Помогите исправить ошибки.',
                'items': [('You run two laps! →', ['Run two laps!', 'Run two laps.']), ('No stop! →', ["Don't stop!", 'Do not stop!']),
                          ('Lets play a game! →', ["Let's play a game!", "Let's play a game."]), ("Don't afraid! →", ["Don't be afraid!", 'Do not be afraid!'])]},
        'auction': [("Let's play a game!", True, ''), ('Lets play a game!', False, "Let's play a game!"), ("Don't run!", True, ''), ('No run!', False, "Don't run!"),
                    ('Be careful!', True, ''), ('You be careful!', False, 'Be careful!'), ("Don't be afraid!", True, ''), ("Don't afraid!", False, "Don't be afraid!")],
        'pron': {'title': 'friendly instructions', 'task': 'Coaches sound friendly and clear: the voice goes up and down on the important word. Press 🔊 and repeat — like a coach!',
                 'task_ru': 'Тренер говорит дружелюбно и чётко: голос «играет» на главном слове. Слушайте и повторяйте — как тренер!',
                 'list': [('Well done!', 'well <u>DONE</u>!'), ('Good job!', 'good <u>JOB</u>!'), ("Let's try again!", "let's try a<u>GAIN</u>!"), ("Don't stop!", "don't <u>STOP</u>!")],
                 'pick': [('coach', 'coach', ['coach', 'couch', 'catch']), ('team', 'team', ['team', 'time', 'tim']), ('match', 'match', ['match', 'much', 'march'])]},
        'speaking': {'title': 'you and your work', 'questions': ['What sport do you coach?', 'How old are the children in your group?', 'What do you do in a warm-up?',
                                                                  'What do you say when a child makes a mistake?', 'What do the children love most in training?', 'Why do you like your job?'],
                     'phrases': ['I coach… / I teach…', 'The children are … years old.', 'In a warm-up we…', "I say: «Good try! Let's try again!»"],
                     'task': ('You are the coach: give a warm-up in English.', 'Вы — тренер: проведите разминку на английском.')},
        'task': {'task': "You are the coach! Your teacher is a child at your training. Give a short warm-up in English: 5–6 instructions. Use Let's…, Don't…, and praise: «Good job!». Then swap: the teacher is the coach and you do the exercises.",
                 'task_ru': 'Вы — тренер, преподаватель — ребёнок на тренировке. Проведите разминку из 5–6 команд, потом поменяйтесь ролями.',
                 'plan': ["Hello, everybody! Let's start!", 'Run … / Jump … / Stretch …', "Don't … !", 'Good job! / Well done!', "Let's finish with …"],
                 'report': ["Let's start with…", 'Now run / jump / stretch…', "Don't stop!", 'Good job, everybody!']},
        'writing': {'title': 'a message to parents', 'task': 'Write a short message to the parents in your group: 5 sentences. Tell them about the next training. Use the plan — it is easier than it looks!',
                    'task_ru': 'Короткое сообщение родителям вашей группы — 5 предложений о следующей тренировке. По плану это проще, чем кажется!',
                    'example': "Dear parents, Our next training is on Tuesday at 5 p.m. Please bring water and sports shoes. Don't be late — we start with a warm-up. "
                               "On Saturday we have a short match, so let's come and cheer! Best wishes, Mia",
                    'placeholders': ['Dear parents,', 'Our next training is on … at …', 'Please bring …', "Don't …", "Let's … ! Best wishes, …"]},
        'reflect': ['Today I learned…', 'Easy for me: … · Difficult for me: …', 'One English instruction I can use at work: …'],
        'cans': [('I can understand a coach talking to a new helper', 'понять разговор тренера с помощником'), ('I can use 10 words about training and sport', 'использовать 10 слов о тренировках'),
                 ("I can give instructions: Run! · Don't stop! · Let's play!", 'давать команды по-английски'), ('I can read a short guide and write a message to parents', 'прочитать памятку и написать сообщение родителям')],
        'hw': {'words_select': [('a person who trains a team →', 'a coach', ['a coach', 'a team', 'a match'], ''), ('easy exercises before sport →', 'a warm-up', ['a warm-up', 'a whistle', 'a mistake'], ''),
                                ('calm when something takes a long time →', 'patient', ['patient', 'nervous', 'fast'], '')],
               'listen': [('whistle', 'whistle', ['whistle', 'whisper', 'wish']), ('stretch', 'stretch', ['stretch', 'street', 'stress']), ('encourage', 'encourage', ['encourage', 'courage', 'engage'])],
               'words_gaps': [("Let's", ['stretch'], 'for five minutes.'), ('Make two', ['teams'], 'of six.'), ('They', ['practise', 'practice'], 'every Tuesday.')],
               'gaps': ('Write the instruction.', 'Напишите команду.', [('', ['Jump'], 'three times!', 'jump ✅'), ('', ["Don't touch", 'Do not touch'], 'the ball with your hands!', 'touch ❌'),
                                                                       ('', ["Let's"], 'try again!', 'вместе'), ('', ['Be'], 'patient.', 'patient'), ('', ['Stop'], 'and listen, please.', 'stop ✅')]),
               'fix': [('You stretch now! →', ['Stretch now!']), ('No shout, please. →', ["Don't shout, please.", 'Do not shout, please.']), ('Lets go! →', ["Let's go!"])],
               'order': [(["Let's", 'finish', 'with a game.'], "Let's finish with a game."), (["Don't", 'be', 'afraid!'], "Don't be afraid!")]},
        'case': {'bad': [("You don't run!", "Don't run!"), ('No shout!', "Don't shout!"), ('Lets play!', "Let's play!")],
                 'ok': ['Run two laps, please.', "Don't stop!", "Let's play a short match.", 'Be careful!']},
    })


def build():
    return [alina()]
