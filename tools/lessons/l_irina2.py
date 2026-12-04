"""Ирина (A1–A2), урок 1B «Busy Days at the Sunrise» — продолжает урок 1A «A Fresh Start» (present simple, работа за границей).
Та же героиня: Анна получила работу администратора в отеле Sunrise на Мальте (объявление из урока 1A).
Грамматика — следующий шаг после present simple: present continuous (что происходит сейчас / на этой неделе)
и разница «обычно — сейчас». Повторяем слова урока 1A: guest, booking, abroad, experience, improve.
Ирина ленится читать и писать — поэтому текст и письмо короткие, много устных шагов и ролевая игра на ресепшене."""
from flex import *

DATE = '2026-12-08'


def irina2():
    def reception(ids):
        return (rubric('a', 'Role-play: you are the receptionist! Your teacher is a guest with a problem. Answer the phone and help.',
                       'Ролевая игра: вы — администратор отеля. Преподаватель — гость с проблемой. Ответьте на звонок и помогите.')
                + roleplay(('You — the receptionist', ['Answer the phone: Good evening, reception!', 'Ask: How can I help?', 'Say sorry.', 'Say what you are doing now to help.']),
                           ('Your teacher — the guest', ['Says: My room is very noisy.', "Says: My key card isn't working.", 'Asks: What are you doing about it?']))
                + phrases(['Good evening, reception. How can I help?', "I'm sorry about that.", "I'm looking for a new room for you now.",
                           'Our engineer is coming.', "I'm checking the bookings."])
                + rubric('b', 'Now ask your teacher about her week and write her answers.',
                         'Теперь спросите преподавателя про её неделю и запишите ответы.')
                + survey(ids, ['What are you doing this week?', 'What are you reading at the moment?', 'What do you usually do on Sundays?',
                               'Are you working a lot this week?']))

    return std({
        'id': 'irina-2', 'prefix': 'ir2', 'owner': 'irina', 'code': '1B', 'title': 'Busy Days at the Sunrise', 'level': 'A1–A2', 'category': 'Work abroad · hotel life',
        'minutes': '75 min', 'grammar_line': "Present continuous: I'm working now · What are you doing? · usually or now?", 'date': DATE,
        'gvp': {'g': "present continuous for now and this week: I'm working, she isn't working, What are you doing?; present simple or present continuous?",
                'v': 'hotel work: reception, shifts, guests and problems', 'p': 'the -ing sound: working, sitting, writing'},
        'eyebrow': 'IRIS SCHOOL · Ирина · урок 1B', 'tags': ['A1–A2', 'Work abroad', 'Hotel', 'Present continuous'],
        'lead': 'Anna got the job! Now she works at the Sunrise Hotel in Malta. Listen to her call home, read her short blog post '
                "and learn to say what is happening now: I'm working, I'm writing, What are you doing?",
        'think': ('What do you do at work every day? And what are you doing this week?', 'Что вы делаете на работе каждый день? А что на этой неделе? Можно по-русски — это разминка.',
                  ['Every day I…', 'This week I…', 'Right now I…']),
        'warm': ('Remember the last lesson? A quick check: present simple.', 'Вспомним прошлый урок: present simple. Выберите лучший ответ.', [
            ('Anna ___ with tourists.', ['works', 'work', 'working'], 0),
            ('___ you speak English at work?', ['Do', 'Are', 'Does'], 0),
            ('She ___ write long emails.', ["doesn't", "don't", "isn't"], 0),
            ('The working day ___ at eight.', ['starts', 'start', 'is start'], 0),
            ('I want to ___ my English.', ['improve', 'apply', 'book'], 0)]),
        'aims': ['understand a phone call from a hotel abroad', 'use 10 words about hotel work',
                 "talk about now: I'm working, What are you doing?", "see the difference: I work every day / I'm working now",
                 'read a short blog post and write a short message'],
        'listen': {'title': 'a call from Malta', 'task': 'Anna calls her sister Lena. Listen once: where is Anna right now?',
                   'task_ru': 'Анна звонит сестре Лене. Где Анна прямо сейчас?',
                   'head': 'A call home', 'names': {'f2': 'Lena', 'f': 'Anna'}, 'emoji': '📞',
                   'lines': [('f2', "Hi, Anna! How's Malta? What are you doing right now?"),
                             ('f', "Hi, Lena! I'm sitting at reception. It's my break, so I'm drinking a coffee."),
                             ('f2', "So, how's the new job?"),
                             ('f', "It's great, but it's busy! Usually I work from eight to four. I check the bookings and I answer the phone."),
                             ('f2', 'And this week?'),
                             ('f', "This week I'm working the evening shift, because my colleague Maria is ill. So I'm meeting a lot of new guests. They check in late!"),
                             ('f2', 'Are you speaking English all day?'),
                             ('f', "Yes, I am! And I'm writing a lot of emails. My writing is improving."),
                             ('f2', "That's great! Are the guests nice?"),
                             ('f', "Most of them are very nice. But today a guest is complaining. His room is too noisy, so I'm looking for a new room for him."),
                             ('f2', 'Oh no! Do you like Malta?'),
                             ('f', "I love it. The sun shines every day! But I'm a bit homesick. I miss you and Mum."),
                             ('f2', 'We miss you too! Call me on Sunday.'),
                             ('f', 'OK! Oh, a guest is coming. Bye, Lena!')],
                   'gist': ('Where is Anna right now?', ['at reception, on her break', 'at home in Kazan', 'on the beach'], 0),
                   'details': [('What does Anna usually do at work?', ['She checks bookings and answers the phone.', 'She cooks in the restaurant.', 'She cleans the rooms.'], 0),
                               ('Why is she working the evening shift this week?', ['Her colleague is ill.', 'She likes evenings.', 'The manager is on holiday.'], 0),
                               ("What is the guest's problem?", ['His room is too noisy.', "His key card isn't working.", 'He wants breakfast.'], 0),
                               ('How does Anna feel?', ['a bit homesick', 'very angry', 'bored'], 0),
                               ('When does Lena want a call?', ['on Sunday', 'tonight', 'next month'], 0)],
                   'notes': [('Right now Anna is drinking a', ['coffee'], '.'), ('Usually Anna works from eight to', ['four', '4'], '.'),
                             ('This week she is working the evening', ['shift'], '.'), ('Her writing is', ['improving'], '.')]},
        'vocab': {'title': 'hotel work', 'theme': 'Working at a hotel', 'cards': [
            ('reception', 'the place in a hotel where guests arrive', 'ресепшен, стойка администратора', "I'm sitting at reception.", '🛎️'),
            ('a shift', 'the hours you work, for example 8 to 4', 'смена', "I'm working the evening shift.", '🕗'),
            ('to check in', 'to arrive at a hotel and get your key', 'заселяться', 'Guests check in at two o\'clock.', '🧳'),
            ('to check out', 'to pay and leave a hotel', 'выезжать из отеля', 'He checks out on Friday.', '👋'),
            ('a key card', 'a plastic card that opens your room', 'карта-ключ', "My key card isn't working.", '💳'),
            ('a complaint', 'when a guest says something is wrong', 'жалоба', 'I have a complaint about my room.', '😠'),
            ('noisy', 'with a lot of loud sounds', 'шумный', 'The room is too noisy.', '🔊'),
            ('ill', 'not well, not healthy', 'больной, болеет', 'My colleague is ill today.', '🤒'),
            ('a break', 'a short time when you stop working', 'перерыв', "It's my break, so I'm drinking a coffee.", '☕'),
            ('homesick', 'sad because you are far from home', 'скучающий по дому', "I'm a bit homesick.", '🏠')],
            'match': [('the hours you work, for example 8 to 4 →', 'a shift', ['a shift', 'a break', 'a booking'], ''),
                      ('when a guest says something is wrong →', 'a complaint', ['a complaint', 'a key card', 'reception'], ''),
                      ('to pay and leave a hotel →', 'to check out', ['to check out', 'to check in', 'to apply for'], ''),
                      ('sad because you are far from home →', 'homesick', ['homesick', 'noisy', 'ill'], ''),
                      ('a short time when you stop working →', 'a break', ['a break', 'a shift', 'a guest'], '')],
            'gaps': [("I'm sitting at", ['reception'], '.'), ('The room is too', ['noisy'], '.'), ('My colleague is', ['ill'], 'today.'),
                     ('My key', ['card'], "isn't working.")]},
        'notice': ("Look at Anna's sentences. What happens now? What happens usually?", 'Посмотрите на фразы Анны. Что происходит сейчас, а что — обычно?',
                   ["Right now I<mark>'m sitting</mark> at reception.", 'Usually I <mark>work</mark> from eight to four.',
                    "This week I<mark>'m working</mark> the evening shift.", '<mark>Are</mark> you <mark>speaking</mark> English all day?'],
                   [('Now, at the moment:', ["I'm sitting", 'I sit', 'I sat'], 0), ('Usually, every day:', ['I work', "I'm working", 'I worked'], 0),
                    ('Present continuous = am / is / are + verb + …', ['-ing', '-s', '-ed'], 0)]),
        'grammar': {'title': 'present continuous', 'head': "I'm working now · What are you doing?",
                    'idea': 'На прошлом уроке был <b>present simple</b> — что мы делаем <b>обычно</b>: I work every day. '
                            'Сегодня — <b>present continuous</b>: что происходит <b>сейчас</b> или <b>в эти дни</b>: I<b>\'m working</b> now. '
                            'Форма: <b>am / is / are + глагол-ing</b>. «Не» — I\'m <b>not</b> working, she <b>isn\'t</b> working. '
                            'Вопрос — <b>Are</b> you working? <b>What are</b> you doing?',
                    'choose': [('usually, every day, often, on Mondays', 'present simple: I work · she works'),
                               ('now, right now, today, this week', "present continuous: I'm working · she's working")],
                    'rows': [[('I', 'a'), ("'m", 'd'), ('sitting', 'd'), ('at reception.', 'b')], [('She', 'a'), ("'s", 'd'), ('working', 'd'), ('this week.', 'b')],
                             [('What', 'c'), ('are', 'd'), ('you', 'a'), ('doing?', 'd')]],
                    'note': 'Как добавить -ing: work → working · write → writing (без e) · sit → sitting, swim → swimming (двойная буква). '
                            'Слова-подсказки: now, right now, at the moment, today, this week → -ing; usually, every day, often → present simple.',
                    'examples': [('☕', "I'm drinking coffee right now."), ('🏨', 'I usually check the bookings in the morning.'),
                                 ('🌙', "This week she's working the evening shift."), ('❓', 'What are you doing?')],
                    'traps': [('I working now.', "I'm working now.", 'Нужен am / is / are.'), ("I'm work every day.", 'I work every day.', 'Каждый день → present simple.'),
                              ('Are you speak English now?', 'Are you speaking English now?', 'После are — глагол с -ing.')],
                    'ex1': ('Write the correct form: usually or now?', 'Напишите правильную форму: обычно или сейчас?', [
                        ('Right now I', ["'m answering", 'am answering'], 'the phone.', 'answer'), ('I usually', ['start'], 'at eight.', 'start'),
                        ('Look! The guests', ["'re checking in", 'are checking in'], '.', 'check in'), ('Anna', ['works'], 'five days a week.', 'work'),
                        ('This week she', ["isn't working", 'is not working', "'s not working"], 'in the morning.', '➖ work'), ('What', ['are'], 'you doing now?', '❓')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['is', 'Anna', 'writing', 'an email.'], 'Anna is writing an email.'),
                                                                               (['are', 'What', 'you', 'doing?'], 'What are you doing?'),
                                                                               (['usually', 'I', 'start', 'at eight.'], 'I usually start at eight.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': "Anna's blog", 'task': 'Anna writes a short blog post. Read it: is Anna happy?',
                  'task_ru': 'Анна пишет короткий пост в блоге. Прочитайте: Анна довольна?',
                  'head': 'My first week at the Sunrise', 'small': 'a blog post · about 100 words', 'text': [
                      'Hello from Malta! 🌞',
                      'I work at the Sunrise Hotel. I usually start at eight. I check the bookings, I answer the phone and I help guests with their key cards.',
                      "But this week is different. The hotel is very full, because there is a big conference in the city. So I'm working long shifts and I'm learning a lot!",
                      "Right now I'm writing this post on my break. A family from Australia is checking in, and the children are playing near reception. "
                      "My colleague Mark is dealing with a complaint — the Wi-Fi isn't working again!",
                      "I'm tired, but I'm happy. My English is getting better every day."],
                  'tf': [('Anna usually starts work at eight.', True), ('This week the hotel is empty.', False), ('A family from Australia is checking in.', True),
                         ('Anna is dealing with a complaint.', False), ('Anna is happy.', True)],
                  'gaps': ('Find the verbs in the post.', 'Найдите глаголы в посте.', [('I usually', ['start'], 'at eight.', 'start'),
                                                                                    ('So I', ["'m working", 'am working'], 'long shifts.', 'work'),
                                                                                    ('The children', ["'re playing", 'are playing'], 'near reception.', 'play')])},
        'extra': [('reception', 'Speaking', 'role-play: at reception', '10 min', reception)],
        'mix': {'title': "Anna's messages", 'task': 'Anna writes quick messages on her break. Correct the mistakes.', 'task_ru': 'Анна пишет сообщения на перерыве. Исправьте ошибки.',
                'items': [('I am work at reception now. →', ["I'm working at reception now.", 'I am working at reception now.']),
                          ("She's checking the bookings every morning. →", ['She checks the bookings every morning.']),
                          ('What you are doing? →', ['What are you doing?']),
                          ('The guests is sleeping. →', ['The guests are sleeping.'])]},
        'auction': [("I'm sitting at reception now.", True, ''), ('I working today.', False, "I'm working today."), ('She usually starts at eight.', True, ''),
                    ("I'm checking the bookings every day.", False, 'I check the bookings every day.'), ('What are you doing?', True, ''),
                    ('Are you speak English now?', False, 'Are you speaking English now?'), ("My colleague isn't working this week.", True, ''),
                    ('Look! A guest come.', False, 'Look! A guest is coming.')],
        'pron': {'title': 'the -ing sound', 'task': 'Working, sitting, writing — listen to the end: /ɪŋ/, not /ɪn/. Press 🔊 and repeat.',
                 'task_ru': 'Слушайте окончание -ing: звук /ŋ/ — «в нос», без чёткого «г».',
                 'list': [('working', 'work<u>ing</u> /ɪŋ/'), ('checking in', 'check<u>ing</u> in'), ('sitting', 'sit<u>ting</u>'),
                          ('What are you doing?', 'what are you <u>DO</u>ing?')],
                 'pick': [('sitting', 'sitting', ['sitting', 'setting', 'sit']), ('working', 'working', ['working', 'walking', 'work']),
                          ('writing', 'writing', ['writing', 'riding', 'write'])]},
        'speaking': {'title': 'now and usually', 'questions': ['What are you doing right now?', 'What do you usually do in the morning?',
                                                               'What are you reading or watching this week?', 'Are you working a lot this week?',
                                                               'What do receptionists do every day?', 'What are you learning in English at the moment?'],
                     'phrases': ["Right now I'm…", 'Usually I…', "This week I'm…", "At the moment I'm learning…"],
                     'task': ('A video call from Malta.', 'Видеозвонок с Мальты.')},
        'task': {'task': 'A video call! Imagine: you work at a hotel abroad. Your teacher calls you. Tell her: what do you usually do at work? '
                         'What are you doing this week? What are you doing right now? Then ask her one question.',
                 'task_ru': 'Представьте: вы работаете в отеле за границей. Преподаватель звонит вам по видео. Расскажите, что вы обычно делаете, '
                            'что делаете на этой неделе и прямо сейчас. Потом задайте ей один вопрос.',
                 'plan': ["Hi! I'm in … . I work at …", 'Usually I … and I …', "This week I'm …", "Right now I'm …", 'A question for my teacher: What are you doing…?'],
                 'report': ['Usually I…', "This week I'm…", "Right now I'm…", 'What about you? What are you doing…?']},
        'writing': {'title': 'a message from abroad', 'task': 'Write a short message to a friend from your new job abroad: 5 sentences. Use the plan!',
                    'task_ru': 'Короткое сообщение другу с новой работы за границей — 5 предложений по плану.',
                    'example': "Hi Lena! I'm in Malta now. I work at a hotel. Every day I check the bookings and answer the phone. "
                               "This week I'm working the evening shift. Right now I'm sitting on the beach! Love, Anna",
                    'placeholders': ['Hi …!', "I'm in … now. I work at …", 'Every day I …', "This week I'm …", "Right now I'm … . Love, …"]},
        'reflect': ['Today I learned…', 'Easy for me: … · Difficult for me: …', 'This week I will read or write in English: …'],
        'cans': [('I can understand a phone call from a hotel abroad', 'понять телефонный разговор об отеле за границей'),
                 ('I can use 10 words about hotel work', 'использовать 10 слов о работе в отеле'),
                 ("I can say what is happening now: I'm working", 'сказать, что происходит сейчас'),
                 ('I can choose: I work every day or I\'m working now', 'выбрать: обычно или сейчас')],
        'hw': {'words_select': [('the hours you work, for example 8 to 4 →', 'a shift', ['a shift', 'a break', 'a key card'], ''),
                                ('when a guest says something is wrong →', 'a complaint', ['a complaint', 'a booking', 'reception'], ''),
                                ('sad because you are far from home →', 'homesick', ['homesick', 'ill', 'busy'], '')],
               'listen': [('reception', 'reception', ['reception', 'recession', 'receipt']), ('a shift', 'a shift', ['a shift', 'a ship', 'a sheep']),
                          ('a complaint', 'a complaint', ['a complaint', 'complete', 'a compliment'])],
               'words_gaps': [('Guests', ['check'], "in at two o'clock."), ('I have a short', ['break'], 'at twelve.'), ('My key', ['card'], "isn't working.")],
               'gaps': ('Usually or now? Write the correct form.', 'Обычно или сейчас? Напишите правильную форму.', [
                   ('Anna usually', ['starts'], 'at eight.', 'start'), ('Right now she', ["'s drinking", 'is drinking'], 'coffee.', 'drink'),
                   ('I', ["'m not working", 'am not working'], 'today.', '➖ work'), ('', ['Do'], 'you work on Sundays?', '❓ usually'),
                   ('', ['Are'], 'you watching TV now?', '❓ now')]),
               'fix': [('I am sit at reception now. →', ["I'm sitting at reception now.", 'I am sitting at reception now.']),
                       ("She's working here every day. →", ['She works here every day.']), ('What you are doing? →', ['What are you doing?'])],
               'order': [(['is', 'She', 'checking in', 'a guest.'], 'She is checking in a guest.'),
                         (['usually', 'We', 'have', 'a break at twelve.'], 'We usually have a break at twelve.')]},
        'case': {'bad': [('I working now.', "I'm working now."), ("I'm checking the bookings every day.", 'I check the bookings every day.'),
                         ('What you are doing?', 'What are you doing?')],
                 'ok': ["I'm sitting at reception.", 'I usually start at eight.', "This week she's working the evening shift.", 'What are you doing?']},
    })


def build():
    return [irina2()]
