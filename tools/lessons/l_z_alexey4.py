"""A1 • 1D. Follow-up to Where Is Room Six?"""
from kit import (Ids, bank, deck, ex_select, games_block, lesson, lines,
                 listening, mc, reading, rubric, section, send_box, vocab_of)


def build():
    lid = 'alexey-4'
    ids = Ids('ax1d')
    title = 'Coffee Before the Meeting'
    topic = 'I’d like … · Would you like …? · How much is it?'
    meta = dict(id=lid, owner='alexey', code='1D', title=title, level='A1',
                category='At a café', minutes='60 min', grammar=topic,
                date='2026-12-17', draft=False, hwSection='ax1d-hw-prep',
                gvp=dict(g=topic, v='Breakfast, prices and orders', p='I like and I’d like'))
    secs = []

    def add(key, label, heading, minutes, body):
        sid = 'ax1d-' + key
        secs.append((sid, label, section(sid, label, heading, minutes, body)))

    add('start', 'Warm-up', 'Where is the café?', '4 min',
        reading('Back at the conference', 'Вспомните маршрут из урока 1C.',
                ['It’s 9:40. The meeting is at ten in Room 6. The café is opposite the entrance. Room 6 is next to the lift on the first floor.',
                 'Emma is at the entrance. Help her find the café and Room 6.'])
        + lines(ids, ['The café is …', 'Room 6 is …']))
    cards = [
        ('coffee', '', 'кофе', 'A small coffee, please.', '☕'),
        ('tea', '', 'чай', 'Tea with milk, please.', '🫖'),
        ('milk', '', 'молоко', 'No milk, thank you.', '🥛'),
        ('sandwich', '', 'сэндвич', 'I’d like a cheese sandwich.', '🥪'),
        ('apple juice', '', 'яблочный сок', 'Would you like some apple juice?', '🍎'),
        ('cake', '', 'пирожное', 'A piece of cake, please.', '🍰'),
        ('to go', '', 'с собой', 'Two coffees to go, please.', '🛍️'),
        ('receipt', '', 'чек', 'Can I have a receipt?', '🧾')]
    menu = reading('Conference Café', 'Цены за одну порцию',
                   ['Tea £2  ·  Coffee £3  ·  Apple juice £2',
                    'Cheese sandwich £4  ·  Cake £3  ·  Milk is free.'])
    add('words', 'Vocabulary', 'What’s on the menu?', '4 min',
        rubric('a', 'Listen, repeat and turn the cards over.', 'Послушайте и повторите. Нажмите на карточку, чтобы увидеть перевод.')
        + bank('1D', 'At the café', cards) + menu
        + ex_select(ids, [('Яблочный сок', 'apple juice', ['milk', 'tea', 'apple juice'], ''),
                          ('С собой', 'to go', ['to go', 'tea', 'cake'], ''),
                          ('Чек', 'receipt', ['coffee', 'receipt', 'milk'], ''),
                          ('Молоко', 'milk', ['milk', 'cake', 'sandwich'], '')]))
    from kit import ex_gaps
    add('lex','Word practice','At the counter','4 min',
        rubric('a','Read and complete.', 'Впишите слова без подсказки из меню. Затем прочитайте заказ.')
        + ex_gaps(Ids('ax1d-lex'),[('A cup of','tea',', please.','чай'),('Black','coffee',', please.','кофе'),('No','milk',', thank you.','молоко'),('A cheese','sandwich',', please.','сэндвич'),('A glass of','apple juice',', please.','яблочный сок'),('A piece of','cake',', please.','пирожное'),('Two teas','to go',', please.','с собой'),('Can I have a','receipt','?','чек')])
        + rubric('b','Test the barista.', 'Закажите два пункта по памяти. Исправьте одну ошибку в ответе продавца.'))
    dialogue = [('f', 'Good morning. What would you like?'),
                ('m', 'I’d like a coffee and a cheese sandwich, please.'),
                ('f', 'Would you like milk in your coffee?'),
                ('m', 'Yes, please. And a tea for my friend.'),
                ('f', 'Anything else?'),
                ('m', 'No, thank you. How much is that?'),
                ('f', 'Nine pounds. For here or to go?'),
                ('m', 'To go, please. Can I have a receipt?'),
                ('f', 'Of course. Here you are.')]
    add('listen', 'Listening', 'Alex orders breakfast', '6 min',
        rubric('a', 'Listen twice.', 'Сначала назовите два напитка. Затем послушайте ещё раз и проверьте сумму.')
        + listening('ax1d-cafe', dialogue, 'At the counter', names={'m':'Alex','f':'Barista'})
        + deck('Check the order', [
            mc(ids('q'), 'What is in the coffee?', ['Milk', 'Juice', 'Tea']),
            mc(ids('q'), 'What is the drink for the friend?', ['Coffee', 'Tea', 'Apple juice'], 1),
            mc(ids('q'), 'How much is the order?', ['Seven pounds', 'Ten pounds', 'Nine pounds'], 2),
            mc(ids('q'), 'Where will Alex take the food?', ['Away from the café', 'To a café table'], 0)]))
    add('grammar', 'Grammar', 'I like or I’d like?', '7 min',
        reading('At the counter', 'I’d like = I would like. В заказе это вежливое «мне, пожалуйста».',
                ['I like tea. — Я люблю чай.', 'I’d like a tea, please. — Мне один чай, пожалуйста.',
                 'Would you like milk? — Хотите молока?', 'Yes, please. / No, thank you.',
                 'How much is the sandwich? How much are two sandwiches?'])
        + ex_select(ids, [('Я люблю кофе. I', 'like', ['like', 'would like'], 'coffee.'),
                          ('Мне чай, пожалуйста.', 'I’d like', ['I’d like', 'I likes'], 'a tea, please.'),
                          ('', 'Would', ['Would', 'Are'], 'you like milk?'),
                          ('How much', 'is', ['are', 'is'], 'the cake?'),
                          ('How much', 'are', ['is', 'are'], 'two coffees?'),
                          ('I would', 'like', ['like', 'likes'], 'a sandwich.')]))
    add('sound','Pronunciation','Listen for the little d','3 min',
        listening('ax1d-pair', [('m','I like coffee.'), ('m','I’d like a coffee.'), ('f','I’d like a tea, please.'), ('f','I like tea.')],
                  'A preference or an order?', names={'m':'Alex','f':'Emma'})
        + rubric('a','Which lines are orders?', 'В каких двух репликах делают заказ? Повторите их, затем замените напиток.')
        + deck('Listen again', [mc(ids('q'),'Which lines are orders?', ['1 and 4','2 and 3','3 and 4'],1)]))
    add('read','Reading','The extra cake','5 min', menu
        + reading('A new order for Raj', 'Проверьте другой заказ. Сравните сообщение и чек.',
                  ['Raj: “I’d like an apple juice and a cheese sandwich, please. No cake today. I have seven pounds.”',
                   'Receipt • 9:48 • Apple juice £2 · Cheese sandwich £4 · Cake £3 · Total £9.',
                   'The meeting starts at 10:00. It takes five minutes to walk to Room 6.'])
        + deck('Spot the problem', [
            mc(ids('q'),'What is extra?', ['A cake','A coffee','A sandwich']),
            mc(ids('q'),'How much is the correct order?', ['£7','£6','£9'],1),
            mc(ids('q'),'How much money will Raj have left?', ['£2','£3','£1'],2),
            mc(ids('q'),'When must Raj leave the café at the latest?', ['9:55','10:00','9:59'])])
        + lines(ids,['Excuse me, I didn’t order …']))
    z = Ids('ax1d-more')
    from kit import ex_gaps, ex_order, say_list
    add('practice','Grammar practice','My usual breakfast or today’s order?', '6 min',
        reading('Every day → today','Обычно говорим I like. Для заказа сейчас используем I’d like. После would ставим like без окончания.', ['I like juice, but today I’d like tea.','Would you like milk? Yes, please. / No, thank you.'])
        + ex_gaps(z,[('I would','like','a sandwich, please.','like'),('How much','are','two teas?','be'),('How much','is','the juice?','be'),('Would','you','like milk?','ты')])
        + ex_order(z,[(['tea','I’d','a','like'],'I’d like a tea'),(['like','you','Would','milk'],'Would you like milk')])
        + say_list([('I like tea.','I like tea.'),('I’d like tea, please.','I’d like tea, please.')]))
    add('discussion','Discussion','Breakfast together','4 min',
        reading('Ask your teacher','Выбери два вопроса. Сначала ответь сам, затем спроси собеседника и уточни одну деталь.', ['What do you like for breakfast?','Would you like tea or juice today?','What can we buy for £5?','Do you like milk in coffee?','And you? • With milk? • How much is that?']))
    add('role','Speaking','A café for two','9 min', menu
        + reading('Round 1 • Customer', 'У вас £8. Закажите два напитка и еду. Уточните цену и попросите чек.',
                  ['I’d like …, please. / How much is that? / To go, please.'])
        + reading('Round 2 • Barista', 'Поменяйтесь ролями. Кофе закончился. Предложите замену, уточните заказ и назовите сумму.',
                  ['Sorry, we have no coffee. / Would you like …? / Anything else? / That’s … pounds.'])
        + lines(ids,['My order …','Total £ …','My new drink …']))
    add('retry','Try again','A surprise order','5 min',menu
        + reading('First try','Запиши удачную реплику из первого заказа. Вместе исправьте одну ошибку. Закрой образец.', ['Order a drink and a snack for £6. Ask for the total.'])
        + '<details><summary>Barista · Только для продавца</summary><p>No cake today. Offer a sandwich. Ask about milk. Wait for the customer to check the price.</p></details>'
        + lines(z,['My better line…','The new order and price…'])
        + '<details><summary>Check · Проверь себя</summary><p>Tea or apple juice plus a sandwich costs £6. Coffee plus a sandwich costs £7.</p></details>')
    add('review','Review','Ready for the meeting?','3 min',
        rubric('a','Close the menu. Say three lines.', 'Скажите, что вы любите, что хотите заказать и как спросить цену.')
        + lines(ids,['I like …','I’d like …','How much …?']))
    add('hw-prep','Homework','Breakfast to go','10 min', menu
        + rubric('a','Write a six-line dialogue.', 'У вас £7. Выберите напиток и еду. Напишите диалог из шести реплик, укажите сумму и прочитайте по ролям.')
        + lines(ids,['Barista: Good …','Customer: I’d like …','Barista: Would you like …?','Customer: … How much …?','Barista: That’s …','Customer: …'])
        + send_box())
    case = dict(bad=[('I would likes tea.', 'I would like tea.'), ('How much are the cake?', 'How much is the cake?'), ('Would you likes milk?', 'Would you like milk?')],
                ok=['I like coffee.', 'I’d like a tea.', 'How much are two coffees?', 'No, thank you.'])
    add('games','Games','Café challenge','Bonus',games_block(lid,[(w,r) for w,_,r,_,_ in cards],case))
    d,h = lesson(meta,{},secs,'1D · English at work','Order breakfast, check a receipt and get to Room 6 on time.', ['A1','At the café','60 min'])
    return [(d,h,vocab_of(cards))]
