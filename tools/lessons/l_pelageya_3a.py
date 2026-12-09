"""Пелагея (A1–A2): 3A «New Year Presents» — полный урок по образцу 2D/2E (методика «Grammar Easy», старт с речёвки и истории в картинках).
Продолжает 2F (наречия: well, fast, beautifully) — теперь сравниваем вещи: cheaper than, bigger than, more beautiful than, better / worse.
Сюжет: Анна и Том выбирают новогодние подарки на зимней ярмарке; повторяются слова из прошлых уроков (a present, a guest, to bake)."""
from flex import *

OWNER = 'pelageya'
DATE = '2026-12-21'


def presents():
    story = [('f', 'Anna and Tom went to the winter market to buy New Year presents.'), ('f', 'First they looked at two teddy bears. The white bear was bigger, but the brown bear was cheaper.'),
             ('f', 'Then Tom found a hat. «This hat is warmer than my hat!» he said.'), ('f', 'At the end they bought hot chocolate. It was better than coffee on a cold day!')]
    return std({
        'id': 'pelageya-11', 'prefix': 'pg11', 'owner': OWNER, 'code': '3A', 'title': 'New Year Presents', 'level': 'A1–A2', 'category': 'Shopping & New Year',
        'minutes': '70 min', 'grammar': 'Comparatives: cheaper than · bigger than · more beautiful than · better / worse', 'date': DATE,
        'gvp': {'g': 'comparative adjectives: -er than, more … than; spelling bigger, easier; irregular better, worse', 'v': 'presents and shopping at a winter market',
                'p': 'weak «than» /ðən/: CHEAPer thən'},
        'eyebrow': 'IRIS SCHOOL · Пелагея · урок 3A', 'tags': ['A1–A2', 'New Year', 'Shopping', 'cheaper · bigger · better'],
        'lead': 'New Year is coming! 🎄 Anna and Tom go to a winter market to choose presents. Which teddy bear is bigger? Which scarf is cheaper? Which present is better? '
                'A chant, a picture story, two listenings and the easiest way to compare things: cheaper than, more beautiful than, better.',
        'think': ('Who do you want to buy New Year presents for? What do you want to buy?', 'Кому вы хотите купить подарки на Новый год? Что?',
                  ['I want to buy a present for…', 'I want to buy…', 'The best present is…']),
        'aims': ['understand a story about buying presents', 'use 10 words about presents and shopping', 'compare things: cheaper than, more beautiful than',
                 'say better and worse'],
        'listen': {'title': 'at the market', 'task': "Anna and Tom choose a present for Grandma. Listen once: what do they buy?", 'task_ru': 'Анна и Том выбирают подарок бабушке. Что они покупают?',
                   'head': 'A present for Grandma', 'names': {'f': 'Anna', 'm': 'Tom', 'f2': 'Seller'}, 'emoji': '🎁',
                   'lines': [('f', 'Look, Tom! Scarves! Grandma loves scarves.'), ('m', 'The red scarf is nice. How much is it?'),
                             ('f2', 'The red scarf is ten euros, and the blue scarf is fifteen.'), ('f', 'The red one is cheaper. But the blue one is softer.'),
                             ('m', 'And it is warmer. Grandma lives in a cold village.'), ('f', "You're right. What about gloves?"),
                             ('f2', 'These gloves are twenty euros. They are more expensive, but they are very beautiful.'), ('m', "Hmm. I think a scarf is better than gloves. Grandma always loses her gloves!"),
                             ('f', 'Ha-ha, true! OK, the blue scarf, please.'), ('f2', 'Here you are. Happy New Year!'), ('m', 'Happy New Year! And now — hot chocolate!')],
                   'gist': ('What do they buy for Grandma?', ['the blue scarf', 'the red scarf', 'gloves'], 0),
                   'details': [('How much is the red scarf?', ['ten euros', 'fifteen euros', 'twenty euros'], 0),
                               ('Which scarf is softer?', ['the blue scarf', 'the red scarf'], 0),
                               ('Where does Grandma live?', ['in a cold village', 'in a big city', 'by the sea'], 0),
                               ('Why are the gloves not a good present?', ['Grandma always loses her gloves.', 'They are too small.', "Grandma doesn't like blue."], 0),
                               ('What do they want after shopping?', ['hot chocolate', 'pancakes', 'ice cream'], 0)],
                   'notes': [('The blue scarf is', ['fifteen', '15'], 'euros.'), ('The red one is', ['cheaper'], '.'), ('The gloves are more', ['expensive'], '.'),
                             ('Tom thinks a scarf is', ['better'], 'than gloves.')]},
        'vocab': {'title': 'presents and shopping', 'theme': 'Presents and shopping', 'cards': [
            ('a market', 'a place with many small shops outside', 'рынок, ярмарка', 'We went to the winter market.', '🎪'),
            ('a scarf', 'you wear it round your neck', 'шарф', 'Grandma loves scarves.', '🧣'),
            ('gloves', 'you wear them on your hands', 'перчатки', 'These gloves are beautiful.', '🧤'),
            ('a teddy bear', 'a soft toy bear', 'плюшевый мишка', 'The white teddy bear is bigger.', '🧸'),
            ('cheap', 'it does not cost a lot', 'дешёвый', 'The red scarf is cheap.', '🪙'),
            ('expensive', 'it costs a lot of money', 'дорогой', 'The gloves are expensive.', '💰'),
            ('soft', 'nice to touch, not hard', 'мягкий', 'The blue scarf is very soft.', '☁️'),
            ('warm', 'not cold', 'тёплый', 'This hat is warm.', '🔥'),
            ('heavy', 'difficult to carry', 'тяжёлый', 'The bag is heavy.', '🏋️'),
            ('How much is it?', 'a question about the price', 'Сколько это стоит?', 'How much is the red scarf?', '🏷️')],
            'match': [('🧣 →', 'a scarf', ['a scarf', 'gloves', 'a market'], ''), ('🧤 →', 'gloves', ['gloves', 'a scarf', 'a teddy bear'], ''),
                      ('it costs a lot of money →', 'expensive', ['expensive', 'cheap', 'soft'], ''), ('not cold →', 'warm', ['warm', 'heavy', 'cheap'], ''),
                      ('difficult to carry →', 'heavy', ['heavy', 'soft', 'warm'], '')],
            'gaps': [('Grandma loves', ['scarves'], '.'), ('The gloves are', ['expensive'], '.'), ('This hat is very', ['warm'], '.'), ('How much', ['is'], 'it?')]},
        'notice': ("Look at Anna's and Tom's sentences. How do they compare two things?", 'Как Анна и Том сравнивают две вещи?',
                   ['The red one is <mark>cheaper</mark>.', 'It is <mark>warmer</mark>.', 'They are <mark>more expensive</mark>.', 'A scarf is <mark>better than</mark> gloves.'],
                   [('cheap → cheaper. Short words get…', ['-er', '-ing', '-s'], 0), ('expensive is a long word. We say…', ['more expensive', 'expensiver', 'most expensive'], 0),
                    ('«лучше, чем» = better ___ gloves.', ['than', 'that', 'then'], 0)]),
        'grammar': {'title': 'comparatives', 'head': 'cheap → cheaper than · expensive → more expensive than · good → better',
                    'idea': 'Сравниваем две вещи. <b>Короткое слово + -er</b>: cheap → <b>cheaper</b>, warm → <b>warmer</b>. '
                            '<b>Длинное слово → more</b>: expensive → <b>more expensive</b>, beautiful → <b>more beautiful</b>. '
                            '«Чем» — <b>than</b>: The red scarf is cheaper <b>than</b> the blue scarf. '
                            'Запомнить два особых: good → <b>better</b> (лучше), bad → <b>worse</b> (хуже).',
                    'choose': [('Короткое слово', 'cheap → cheaper · warm → warmer · soft → softer'), ('Длинное слово', 'expensive → more expensive · beautiful → more beautiful'),
                               ('Особые', 'good → better · bad → worse')],
                    'rows': [[('The red scarf', 'a'), ('is', 'c'), ('cheaper', 'd'), ('than the blue one.', 'b')],
                             [('The gloves', 'a'), ('are', 'c'), ('more expensive', 'd'), ('than the scarf.', 'b')],
                             [('A scarf', 'a'), ('is', 'c'), ('better', 'd'), ('than gloves.', 'b')]],
                    'note': 'big → bigger (две g!) · hot → hotter · easy → easier (y → i) · nice → nicer (+r). Не говорим «more cheaper» — или -er, или more!',
                    'examples': [('🧸', 'The white bear is bigger than the brown bear.'), ('🧣', 'The blue scarf is softer than the red scarf.'),
                                 ('🧤', 'The gloves are more expensive than the scarf.'), ('☕', 'Hot chocolate is better than coffee!')],
                    'traps': [('more cheaper', 'cheaper', 'Или -er, или more — не вместе.'), ('expensiver', 'more expensive', 'Длинное слово → more.'),
                              ('gooder', 'better', 'good → better.')],
                    'ex1': ('Write the comparative.', 'Напишите сравнение.', [
                        ('The red scarf is', ['cheaper'], 'than the blue scarf.', 'cheap'), ('This hat is', ['warmer'], 'than my hat.', 'warm'),
                        ('The white bear is', ['bigger'], 'than the brown bear.', 'big'), ('The gloves are', ['more expensive'], 'than the scarf.', 'expensive'),
                        ('Hot chocolate is', ['better'], 'than coffee.', 'good'), ('Today the weather is', ['worse'], 'than yesterday.', 'bad')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['is', 'The red scarf', 'cheaper.'], 'The red scarf is cheaper.'),
                                                                                (['are', 'The gloves', 'more expensive.'], 'The gloves are more expensive.'),
                                                                                (['better', 'A scarf is', 'than gloves.'], 'A scarf is better than gloves.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': 'a market advert', 'task': 'Read the advert. Which present is the cheapest for you? Which is the best for your family?',
                  'task_ru': 'Прочитайте объявление ярмарки. Какой подарок подойдёт вашей семье?',
                  'head': 'Winter Market: Presents for Everyone! 🎄', 'small': 'an advert · about 90 words', 'text': [
                      'Come to our Winter Market! It is open every day from 10 a.m. to 8 p.m.',
                      '🧸 Teddy bears: small bears are 8 euros, big bears are 15 euros. The big bears are softer!',
                      '🧣 Scarves and gloves: our new scarves are warmer than last year. Gloves are 20 euros.',
                      "🍪 Cookies: we bake them every morning. They are better than cookies from the supermarket — and cheaper too!",
                      '☕ Hot chocolate is 3 euros. It is the best drink on a cold day!'],
                  'tf': [('The market is open every day.', True), ('Big bears are cheaper than small bears.', False), ('The new scarves are warmer than last year.', True),
                         ('They bake the cookies every evening.', False), ('Hot chocolate is 3 euros.', True)],
                  'gaps': ('Find the comparatives in the advert.', 'Найдите сравнения в объявлении.', [('The big bears are', ['softer'], '!', 'soft'),
                                                                                                     ('our new scarves are', ['warmer'], 'than last year.', 'warm'),
                                                                                                     ('They are', ['better'], 'than cookies from the supermarket.', 'good')])},
        'extra': [('chant', 'Chant', 'the comparing chant', '5 min', lambda ids:
                   rubric('a', 'Press 🔊 and say the chant with a rhythm! Clap on the -er words.', 'Нажмите 🔊 и повторяйте в ритме, хлопайте на словах с -er.')
                   + say_list([('Cheap, cheaper — the red one is cheaper!', 'CHEAP, CHEAPer — the RED one is CHEAPer!'),
                               ('Big, bigger — the white bear is bigger!', 'BIG, BIGger — the WHITE bear is BIGger!'),
                               ('Good, better — hot chocolate is better!', 'GOOD, BETter — hot CHOcolate is BETter!')]), 'start'),
                  ('pictures', 'Picture story', 'at the winter market', '8 min', lambda ids:
                   rubric('a', 'Look at the pictures. Listen to the story, then choose the answers.', 'Посмотрите на картинки, послушайте историю и ответьте.')
                   + timeline([('🎄🎪', 'Anna and Tom went to the winter market'), ('🧸🧸', 'the white bear was bigger, the brown bear was cheaper'),
                               ('🎩', 'Tom found a warmer hat'), ('☕', 'hot chocolate was better than coffee')])
                   + listening(ids.p + '-lis', story, 'At the winter market', 'Listen twice', '🎄', {'f': 'Anna'})
                   + ex_select(ids, [('Which bear was bigger? →', 'the white bear', ['the white bear', 'the brown bear'], ''),
                                     ('Which bear was cheaper? →', 'the brown bear', ['the brown bear', 'the white bear'], ''),
                                     ('What was better than coffee? →', 'hot chocolate', ['hot chocolate', 'tea', 'juice'], '')]), 'start')],
        'mix': {'title': "Tom's shopping list", 'task': "Tom's notes have mistakes. Correct them.", 'task_ru': 'В заметках Тома ошибки. Исправьте.',
                'items': [('The red scarf is more cheaper. →', ['The red scarf is cheaper.']), ('The gloves are expensiver. →', ['The gloves are more expensive.']),
                          ('The white bear is biger. →', ['The white bear is bigger.']), ('Hot chocolate is gooder than coffee. →', ['Hot chocolate is better than coffee.'])]},
        'auction': [('The red scarf is cheaper.', True, ''), ('The red scarf is more cheaper.', False, 'The red scarf is cheaper.'), ('The gloves are more expensive.', True, ''),
                    ('The gloves are expensiver.', False, 'The gloves are more expensive.'), ('The white bear is bigger.', True, ''), ('The white bear is biger.', False, 'The white bear is bigger.'),
                    ('A scarf is better than gloves.', True, ''), ('A scarf is better that gloves.', False, 'A scarf is better than gloves.')],
        'pron': {'title': 'weak «than»', 'task': '«than» is short and weak: /ðən/. The strong word is the -er word. Press 🔊 and repeat.', 'task_ru': '«than» звучит коротко и слабо: /ðən/. Ударение — на слове с -er.',
                 'list': [('cheaper than', '<u>CHEAP</u>er thən'), ('bigger than', '<u>BIG</u>ger thən'), ('more expensive than', 'more ex<u>PEN</u>sive thən'),
                          ('A scarf is better than gloves.', 'a <u>SCARF</u> is <u>BET</u>ter thən <u>GLOVES</u>')],
                 'pick': [('cheaper', 'cheaper', ['cheaper', 'cheap', 'chips']), ('warmer', 'warmer', ['warmer', 'warm', 'water']), ('better', 'better', ['better', 'bigger', 'butter'])]},
        'speaking': {'title': 'compare and choose', 'questions': ['Which is better: a book or a toy for New Year?', 'Which is cheaper in your town: a cake or a pizza?',
                                                                   'Which is warmer: a hat or a scarf?', 'Which is more expensive: a phone or a bike?',
                                                                   'Which season is better: winter or summer?', 'What is the best New Year present for you?'],
                     'phrases': ['I think … is better than …', '… is cheaper / warmer / bigger', '… is more expensive / more beautiful', 'For me, the best present is…'],
                     'task': ('Choose a present for a friend and compare two things.', 'Выберите подарок другу и сравните две вещи.')},
        'task': {'task': 'Shopping game! Your teacher is the seller at the winter market. You want a present for someone in your family. Ask «How much is it?», compare two presents and choose one. Then swap: you are the seller!',
                 'task_ru': 'Игра «на ярмарке»: преподаватель — продавец. Спросите цену, сравните два подарка и выберите. Потом поменяйтесь ролями.',
                 'plan': ['Hello! I want a present for my…', 'How much is the … ?', 'The … is cheaper / bigger / softer.', 'The … is more expensive / more beautiful.', 'I think the … is better. I want it, please!'],
                 'report': ['How much is it?', 'This one is cheaper.', 'That one is more beautiful.', "It's better. I'll take it!"]},
        'writing': {'title': 'a message about presents', 'task': 'Write a message to a friend (4–5 sentences): what presents did you see at the market? Compare two things.',
                    'task_ru': 'Сообщение другу (4–5 предложений): какие подарки вы видели? Сравните две вещи.',
                    'example': "Hi Kate! Yesterday I went to the winter market. I saw two teddy bears. The white bear was bigger, but the brown bear was cheaper. "
                               "I bought a blue scarf for Grandma — it is softer than her old scarf. See you soon!",
                    'placeholders': ['Hi…!', 'Yesterday I went to…', 'I saw… The … is cheaper / bigger…', 'I bought… — it is … than…', 'See you soon!']},
        'cans': [('I can understand a story about buying presents', 'понять историю о покупке подарков'), ('I can use 10 words about presents and shopping', 'использовать 10 слов по теме'),
                 ('I can compare things: cheaper than, more beautiful than', 'сравнивать вещи'), ('I can say better and worse', 'сказать «лучше» и «хуже»')],
        'hw': {'words_select': [('🧣 →', 'a scarf', ['a scarf', 'gloves', 'a teddy bear'], ''), ('it does not cost a lot →', 'cheap', ['cheap', 'expensive', 'heavy'], ''),
                                ('nice to touch, not hard →', 'soft', ['soft', 'warm', 'heavy'], '')],
               'listen': [('cheaper', 'cheaper', ['cheaper', 'cheap', 'chips']), ('gloves', 'gloves', ['gloves', 'glass', 'loves']), ('better', 'better', ['better', 'butter', 'bigger'])],
               'words_gaps': [('The gloves are', ['expensive'], '.'), ('This hat is', ['warm'], '.'), ('How much is', ['it'], '?')],
               'gaps': ('Write the comparative.', 'Напишите сравнение.', [('A plane is', ['faster'], 'than a train.', 'fast'), ('My bag is', ['bigger'], 'than your bag.', 'big'),
                                                                         ('This book is', ['more interesting'], 'than that book.', 'interesting'), ('Pancakes are', ['better'], 'than cornflakes!', 'good'),
                                                                         ('The weather today is', ['worse'], 'than yesterday.', 'bad')]),
               'fix': [('My scarf is more warmer. →', ['My scarf is warmer.']), ('This phone is expensiver. →', ['This phone is more expensive.']), ('Tea is gooder than coffee. →', ['Tea is better than coffee.'])],
               'order': [(['is', 'The brown bear', 'cheaper.'], 'The brown bear is cheaper.'), (['better', 'Summer is', 'than winter.'], 'Summer is better than winter.')]},
        'case': {'bad': [('more cheaper', 'cheaper'), ('expensiver', 'more expensive'), ('gooder', 'better')],
                 'ok': ['The red scarf is cheaper.', 'The white bear is bigger.', 'The gloves are more expensive.', 'A scarf is better than gloves.']},
    })


def build():
    return [presents()]
