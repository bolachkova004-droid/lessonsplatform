"""Алексей (A1), урок 1B «Let's Keep in Touch» — продолжает урок 1A «Nice to Meet You» (глагол to be, знакомство с коллегами).
Те же герои (Алекс, Эмма, Радж) встречаются на конференции: регистрация, имя по буквам, телефон и почта, визитки.
Грамматика — следующий шаг после to be: вопросы What's…? Where's…? Who's…? и my / your / his / her / our / their.
Повторяем слова урока 1A: colleague, team, office, manager, engineer, friendly. Числа 13/30 — в произношении."""
from flex import *

DATE = '2026-12-08'


def alexey2():
    def desk(ids):
        return (rubric('a', "Role-play: the registration desk. Your teacher is the receptionist. Answer her questions — and spell!",
                       'Ролевая игра: стойка регистрации. Преподаватель — администратор. Отвечайте и называйте по буквам. Номер и почту можно придумать.')
                + roleplay(('You — a guest', ['Say hello and your name.', 'Spell your surname.', 'Say your company and your job.', 'Say your phone number and your email.']),
                           ('Your teacher — the receptionist', ["Asks: What's your name?", 'Asks: How do you spell it?', 'Gives you a badge and a room number.']))
                + phrases(["My name's…", "It's S-O-K-…", 'My phone number is…', 'My email is … at … dot com.', 'Sorry, can you repeat that?'])
                + rubric('b', 'Now change roles: you are the receptionist. Ask your teacher and write her answers.',
                         'Поменяйтесь ролями: теперь вы администратор. Спросите преподавателя и запишите ответы.')
                + survey(ids, ["What's your name?", 'How do you spell your surname?', "What's your phone number?", "What's your email address?"]))

    return std({
        'id': 'alexey-2', 'prefix': 'al2', 'owner': 'alexey', 'code': '1B', 'title': "Let's Keep in Touch", 'level': 'A1', 'category': 'Work · contacts',
        'minutes': '75 min', 'grammar_line': "What's…? Where's…? Who's…? · my, your, his, her, our, their", 'date': DATE,
        'gvp': {'g': "questions with be: What's…? Where's…? Who's…?; possessive adjectives: my, your, his, her, our, their",
                'v': 'contacts and conferences: names, numbers, emails, business cards', 'p': 'numbers: thirteen or thirty?'},
        'eyebrow': 'IRIS SCHOOL · Алексей · урок 1B', 'tags': ['A1', 'Speaking', 'Contacts', 'my / your / his / her'],
        'lead': 'Alex is at a sales conference. He spells his name, says his phone number and meets Emma again. '
                'Today you learn to give your contacts in English: names, numbers, emails — and to ask «What\'s your…?»',
        'think': ('Who do you give your phone number or email to at work?', 'Кому на работе вы даёте свой телефон или почту? Можно по-русски — это разминка.',
                  ['At work I call / write to…', 'I often give my email to…', 'In English it is difficult to… (spell / say numbers)']),
        'warm': ('Remember the last lesson? A quick check: the verb to be.', 'Вспомним прошлый урок: глагол to be. Выберите лучший ответ.', [
            ('Hi! Nice to meet you.', ['Nice to meet you too.', "I'm a manager.", 'Yes, I am.'], 0),
            ('Are you an engineer?', ["No, I'm not. I'm a manager.", "No, I don't.", 'No, I am manager.'], 0),
            ('Where is Raj from?', ["He's from India.", "She's from India.", 'He from India.'], 0),
            ('Is your team friendly?', ['Yes, it is.', 'Yes, it does.', 'Yes, they is.'], 0),
            ('Emma … an engineer.', ['is', 'are', 'am'], 0)]),
        'aims': ['spell your name and say your phone number', 'understand a conversation at a registration desk', 'use 10 words about contacts and conferences',
                 "ask questions: What's…? Where's…? Who's…?", 'use my, your, his, her, our, their'],
        'listen': {'title': 'the registration desk', 'task': 'Alex is at a conference. Listen once: what does the receptionist give him?',
                   'task_ru': 'Алекс на конференции. Что ему даёт администратор?',
                   'head': 'Welcome to the conference', 'names': {'f': 'Sue', 'm': 'Alex', 'f2': 'Emma'}, 'emoji': '🎤',
                   'lines': [('f', "Good morning! Welcome to the sales conference. What's your name, please?"),
                             ('m', "Good morning. My name's Alex Sokolov."),
                             ('f', 'How do you spell your surname?'),
                             ('m', 'S, O, K, O, L, O, V.'),
                             ('f', "Thank you. And what's your company?"),
                             ('m', "Volga Trade. I'm a manager in the sales team."),
                             ('f', "Great. What's your phone number?"),
                             ('m', "It's eight, nine, one, seven, five, five, five, thirteen, thirty."),
                             ('f', 'Thirteen, thirty. Thank you. And your email address?'),
                             ('m', "It's alex dot sokolov at volgatrade dot com."),
                             ('f', "Perfect. Here's your badge. Your room is Room 4, on the second floor."),
                             ('f2', 'Alex! Hi! Nice to see you again!'),
                             ('m', 'Emma! Hi! How are you?'),
                             ('f2', "I'm fine, thanks. Is this your first conference?"),
                             ('m', "Yes, it is. Where's Raj?"),
                             ('f2', "He's in Room 4. His talk is at eleven. Oh, and here's my business card. My phone number is new."),
                             ('m', 'Thank you! And this is my card. My email is on it.')],
                   'gist': ('What does the receptionist give Alex?', ['a badge', 'a business card', 'a phone'], 0),
                   'details': [("What's Alex's surname?", ['Sokolov', 'Sokolova', 'Socolov'], 0), ("What's his company?", ['Volga Trade', 'Volga Sales', 'Samara Trade'], 0),
                               ('Where is Room 4?', ['on the second floor', 'on the first floor', 'on the fourth floor'], 0), ("Where's Raj?", ['in Room 4', 'at the desk', 'in London'], 0),
                               ("What is new on Emma's card?", ['her phone number', 'her email', 'her job'], 0)],
                   'notes': [("Alex's email: alex.sokolov@", ['volgatrade'], '.com'), ("The end of Alex's phone number: …13,", ['30', 'thirty'], ''),
                             ('Room 4 is on the', ['second', '2nd'], 'floor.'), ("Raj's talk is at", ['eleven', '11'], '.')]},
        'vocab': {'title': 'contacts', 'theme': 'Contacts and conferences', 'cards': [
            ('a first name', 'the name your parents give you: Alex, Emma', 'имя', 'My first name is Alexey.', '🙂'),
            ('a surname', 'your family name', 'фамилия', 'How do you spell your surname?', '🪪'),
            ('to spell', 'to say the letters of a word', 'называть по буквам', 'Can you spell your name, please?', '🔤'),
            ('a phone number', 'the number people call', 'номер телефона', "What's your phone number?", '📱'),
            ('an email address', 'where people send you emails', 'адрес электронной почты', 'My email address is on my card.', '📧'),
            ('a business card', 'a small card with your name, job and contacts', 'визитка', "Here's my business card.", '📇'),
            ('a conference', 'a big meeting with talks for a lot of people', 'конференция', 'The sales conference is in Moscow.', '🎤'),
            ('a badge', 'a card with your name: you wear it', 'бейдж', "Here's your badge.", '📛'),
            ('a floor', 'a level of a building', 'этаж', 'Room 4 is on the second floor.', '🛗'),
            ('a talk', 'a short speech for a group of people', 'выступление, доклад', 'His talk is at eleven.', '🗣️')],
            'match': [('your family name →', 'a surname', ['a surname', 'a first name', 'a badge'], ''),
                      ('a small card with your name, job and contacts →', 'a business card', ['a business card', 'a badge', 'a floor'], ''),
                      ('to say the letters of a word →', 'to spell', ['to spell', 'to talk', 'to meet'], ''),
                      ('a level of a building →', 'a floor', ['a floor', 'a room', 'an office'], ''),
                      ('a big meeting with talks for a lot of people →', 'a conference', ['a conference', 'a team', 'a company'], '')],
            'gaps': [('Can you', ['spell'], 'your surname, please?'), ("Here's my business", ['card'], '.'), ('Room 4 is on the second', ['floor'], '.'),
                     ("What's your phone", ['number'], '?')],
            'more': ('Numbers for phone numbers: write the number in words.', 'Числа для номеров телефона: напишите словами.',
                     [('13 =', ['thirteen'], ''), ('30 =', ['thirty'], ''), ('15 =', ['fifteen'], ''), ('50 =', ['fifty'], ''), ('12 =', ['twelve'], '')])},
        'notice': ('Look at the sentences from the conversation.', 'Посмотрите на фразы из разговора.',
                   ["<mark>What's your</mark> phone number?", "<mark>Where's</mark> Raj?", '<mark>His</mark> talk is at eleven.', "Here's <mark>my</mark> business card."],
                   [("What's = What …", ['is', 'are', 'am'], 0), ('Raj → … talk', ['his', 'her', 'your'], 0), ('Emma → … card', ['her', 'his', 'my'], 0)]),
        'grammar': {'title': 'questions · my, your, his, her', 'head': "What's your name? · His talk is at eleven.",
                    'idea': 'Вопросы со словами <b>What</b> (что, какой) / <b>Where</b> (где) / <b>Who</b> (кто) + <b>is / are</b>: What\'s your name? Where are you from? Who\'s that? '
                            'Слова «мой, твой, его…» стоят <b>перед</b> существительным и не меняются: I → <b>my</b>, you → <b>your</b>, he → <b>his</b>, she → <b>her</b>, '
                            'we → <b>our</b>, they → <b>their</b>.',
                    'choose': [('I · you', 'my name · your name'), ('he · she', 'his email · her email'), ('we · they', 'our office · their office')],
                    'rows': [[('What', 'c'), ("'s", 'd'), ('your', 'a'), ('phone number?', 'b')], [('Where', 'c'), ('are', 'd'), ('your', 'a'), ('colleagues?', 'b')],
                             [('His', 'a'), ('office', 'b'), ('is', 'd'), ('in Room 4.', 'b')]],
                    'note': "What's = What is · Where's = Where is · Who's = Who is. Не путайте: <b>he's</b> = he is (он есть), а <b>his</b> = его. "
                            '<b>his</b> — о мужчине, <b>her</b> — о женщине. <b>their</b> (их) ≠ <b>there</b> (там).',
                    'examples': [('🪪', "What's your surname?"), ('📱', "What's her phone number?"), ('🗣️', 'His talk is at eleven.'), ('🏢', 'Our office is on the second floor.')],
                    'traps': [('What your name?', "What's your name?", 'Нужен is: What is → What\'s.'), ("Emma's card? His card is here.", "Emma's card? Her card is here.", 'Эмма — она → her.'),
                              ('Where they are?', 'Where are they?', 'В вопросе is / are стоит перед «кто».')],
                    'ex1': ('Write the missing word.', 'Вставьте пропущенное слово.', [
                        ('', ["What's", 'What is'], 'your phone number?', '❓ что'), ('', ['Where'], 'is the conference?', '❓ где'),
                        ('Raj is my colleague.', ['His'], 'talk is at eleven.', 'he →'), ('Emma is an engineer.', ['Her'], 'office is in London.', 'she →'),
                        ('We are in the sales team.', ['Our'], 'manager is Olga.', 'we →'), ('Lisa and Tom are engineers.', ['Their'], 'office is in Toronto.', 'they →')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['is', 'What', 'your', 'email address?'], 'What is your email address?'),
                                                                               (['are', 'Where', 'your', 'colleagues?'], 'Where are your colleagues?'),
                                                                               (['card', 'Her', 'is', 'on the table.'], 'Her card is on the table.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': "Emma's email", 'task': 'After the conference Emma writes to Alex. Read the email: who is Sofia?',
                  'task_ru': 'После конференции Эмма пишет Алексу. Прочитайте: кто такая София?',
                  'head': 'Great to see you!', 'small': 'an email · about 100 words', 'text': [
                      'Hi Alex,',
                      'It was great to see you at the conference! Here are the contacts for our team.',
                      'My phone number is new: 8 917 555 2040. My email address is the same: emma.hill@nl-engineering.com.',
                      "Raj's talk was very good! His email is raj.k@nl-engineering.com.",
                      "Our new colleague is Sofia. She's from Madrid. She's in the sales team, so she's your new contact. Her phone number is 8 917 555 3311.",
                      "Our office is in London, but our engineers are in Leeds. Their office is small, but they're very friendly!",
                      'Best wishes,<br>Emma'],
                  'tf': [("Emma's email address is new.", False), ("Raj's talk was good.", True), ('Sofia is from Madrid.', True),
                         ('Sofia is an engineer.', False), ("The engineers' office is in Leeds.", True)],
                  'gaps': ('Find the words in the email.', 'Найдите эти слова в письме.', [('Sofia →', ['Her'], 'phone number is 8 917 555 3311.', 'she'),
                                                                                       ('the engineers →', ['Their'], 'office is small.', 'they'),
                                                                                       ('Emma and her team →', ['Our'], 'office is in London.', 'we')])},
        'extra': [('desk', 'Speaking', 'role-play: check in', '10 min', desk)],
        'mix': {'title': "Alex's contact list", 'task': "Alex writes notes about his new contacts. Correct the mistakes.", 'task_ru': 'Алекс записывает новые контакты. Исправьте ошибки.',
                'items': [('What your surname? →', ["What's your surname?", 'What is your surname?']), ('Where Raj is? →', ['Where is Raj?', "Where's Raj?"]),
                          ('She is Emma. His email is new. →', ['She is Emma. Her email is new.', "She's Emma. Her email is new."]),
                          ('They are engineers. There office is small. →', ['They are engineers. Their office is small.', "They're engineers. Their office is small."])]},
        'auction': [("What's your phone number?", True, ''), ('What your name?', False, "What's your name?"), ('Her office is in London.', True, ''),
                    ('Raj is nice. Her talk is good.', False, 'Raj is nice. His talk is good.'), ('Where are your colleagues?', True, ''),
                    ('Where is they from?', False, 'Where are they from?'), ('Our team is friendly.', True, ''), ('They are nice. There office is big.', False, 'They are nice. Their office is big.')],
        'pron': {'title': 'numbers: 13 or 30?', 'task': 'Thirteen or thirty? Listen to the stress. Press 🔊 and repeat.',
                 'task_ru': 'Тринадцать или тридцать? Слушайте ударение: thirTEEN — THIRty.',
                 'list': [('thirteen, thirty', 'thir<u>TEEN</u> · <u>THIR</u>ty'), ('fifteen, fifty', 'fif<u>TEEN</u> · <u>FIF</u>ty'),
                          ('eighteen, eighty', 'eigh<u>TEEN</u> · <u>EIGH</u>ty'), ("What's your phone number?", "what's your <u>PHONE</u> number?")],
                 'pick': [('thirteen', 'thirteen', ['thirteen', 'thirty', 'three']), ('fifty', 'fifty', ['fifty', 'fifteen', 'five']),
                          ('eighteen', 'eighteen', ['eighteen', 'eighty', 'eight'])]},
        'speaking': {'title': 'you and your colleagues', 'questions': ["What's your first name? How do you spell it?", "What's your surname?", "What's your company?",
                                                       'Where is your office? What floor is it on?', "What's your manager's name?", 'Who is your favourite colleague? What is his or her job?'],
                     'phrases': ['My first name is…', "It's A-L-E-…", 'My office is on the … floor.', "My manager's name is…", 'His / Her name is…'],
                     'task': ('Tell your teacher about you and a colleague.', 'Расскажите о себе и о коллеге.')},
        'task': {'task': 'Make a business card for you and for one colleague. Then tell your teacher about the cards: name, job, company, office, phone, email. '
                         'Your teacher asks questions — spell the names!',
                 'task_ru': 'Сделайте визитку себе и коллеге и расскажите о них. Преподаватель задаёт вопросы — называйте имена по буквам. Номер и почту можно придумать.',
                 'plan': ["My name's … . I'm a … at …", 'My office is in … , on the … floor.', 'My colleague is … . His / Her job is …', 'His / Her phone number is …',
                          "A question for my teacher: What's your…?"],
                 'report': ['This is my card.', 'My email is … at … dot com.', 'This is my colleague… His / Her…', 'Sorry, can you spell that?']},
        'writing': {'title': 'an email with my contacts', 'task': 'Write a short email to Emma: thank her and give your contacts. 5 sentences. You can invent the number!',
                    'task_ru': 'Короткое письмо Эмме: поблагодарите и дайте свои контакты — 5 предложений. Номер можно придумать.',
                    'example': 'Hi Emma, Thank you for your email! My phone number is 8 900 123 4567. My email address is alex.s@volgatrade.com. '
                               'Our office is in Samara, on the third floor. Best wishes, Alex',
                    'placeholders': ['Hi Emma,', 'Thank you for your email!', 'My phone number is … / My email address is …', 'Our office is in … , on the … floor.', 'Best wishes, …']},
        'cans': [('I can spell my name and say my phone number', 'назвать имя по буквам и продиктовать номер'), ('I can understand a conversation at a registration desk', 'понять разговор на регистрации'),
                 ("I can ask: What's…? Where's…? Who's…?", 'задать вопросы со словами what, where, who'), ('I can use my, your, his, her, our, their', 'использовать my, your, his, her, our, their')],
        'hw': {'words_select': [('your family name →', 'a surname', ['a surname', 'a first name', 'a talk'], ''),
                                ('a card with your name: you wear it →', 'a badge', ['a badge', 'a business card', 'a floor'], ''),
                                ('a short speech for a group of people →', 'a talk', ['a talk', 'a conference', 'a surname'], '')],
               'listen': [('a surname', 'a surname', ['a surname', 'a summer', 'a sunrise']), ('a badge', 'a badge', ['a badge', 'a bag', 'a bridge']),
                          ('thirteen', 'thirteen', ['thirteen', 'thirty', 'three'])],
               'words_gaps': [('How do you', ['spell'], 'your name?'), ("Here's my business", ['card'], '.'), ('My office is on the third', ['floor'], '.')],
               'gaps': ('Write the missing word: my, your, his, her, our, their — or a question word.', 'Вставьте my / your / his / her / our / their или вопросительное слово.', [
                   ('Raj is an engineer.', ['His'], 'office is in London.', 'he →'), ('Emma is my colleague.', ['Her'], 'phone number is new.', 'she →'),
                   ('We are a small team.', ['Our'], 'office is on the second floor.', 'we →'), ('', ["What's", 'What is'], 'your email address?', '❓ что'),
                   ('', ['Where'], 'are you from?', '❓ где')]),
               'fix': [('What your name? →', ["What's your name?", 'What is your name?']), ('Emma is nice. His email is new. →', ['Emma is nice. Her email is new.']),
                       ('Where they are from? →', ['Where are they from?'])],
               'order': [(['is', 'What', 'her', 'surname?'], 'What is her surname?'), (['office', 'Our', 'is', 'on the second floor.'], 'Our office is on the second floor.')]},
        'case': {'bad': [('What your name?', "What's your name?"), ('Emma is nice. His card is new.', 'Emma is nice. Her card is new.'), ('Where they are?', 'Where are they?')],
                 'ok': ["What's your phone number?", 'Her office is in London.', 'How do you spell your surname?', 'Our team is friendly.']},
    })


def build():
    return [alexey2()]
