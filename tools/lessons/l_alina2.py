"""1B · Skills and encouragement."""
from kit import (Ids, bank, deck, ex_gaps, ex_select, games_block, lesson,
                 lines, listening, mc, reading, rubric, selfcheck, send_box,
                 section, task, vocab_of)


def build():
    owner = 'alina-2'
    lid = owner + '-2'
    ids = Ids('an2')
    grammar = "Can / can’t for ability · Can you…? · Yes, I can. / No, I can’t."
    meta = dict(id=lid, owner=owner, code='1B', title='Can You Catch It?',
                level='A2', category='Coaching children', minutes='60 min',
                grammar=grammar, date='2026-12-15', draft=False, hwSection='an2-hw-prep',
                gvp=dict(g=grammar, v='ball skills and encouragement', p="can and can’t in short answers"))
    secs = []

    def add(key, label, title, minutes, body):
        sid = 'an2-' + key
        secs.append((sid, label, section(sid, label, title, minutes, body)))

    add('start', 'Warm-up', 'Back at the club', '5 min',
        reading('Mia needs your help', 'A new child is joining the group.',
                ['You have a soft ball and two cones. What game can you play?',
                 'Give one instruction, one negative instruction and one invitation.'])
        + rubric('a', 'Try it aloud. Run! Don’t stop! Let’s play!', 'Вспомните три команды из первого урока. Замените каждое действие своим.')
        + lines(ids, ['Please…', 'Don’t…', 'Let’s…']))

    cards = [
        ('catch', 'stop a moving ball with your hands', 'ловить', 'Can you catch the ball?', '👐'),
        ('throw', 'send a ball through the air', 'бросать', 'Throw it to me.', '🥎'),
        ('roll', 'move a ball along the floor', 'катить', 'Roll it to your partner.', '🟠'),
        ('bounce', 'make a ball hit the floor and come back up', 'ударять мячом об пол', 'Bounce it twice.', '🏀'),
        ('kick', 'hit a ball with your foot', 'бить ногой', 'Kick the ball gently.', '🦶'),
        ('partner', 'a person you work with', 'напарник', 'Find a partner.', '🤝'),
        ('try again', 'have another go', 'попробовать ещё раз', 'Let’s try again.', '🔄'),
        ('well done', 'you did that well', 'молодец', 'Well done! You caught it!', '⭐')]
    add('words', 'Vocabulary', 'Show me the action', '8 min',
        rubric('a', 'Listen, mime and say the word.', 'Послушайте слово и покажите движение. Затем поменяйтесь ролями с преподавателем.')
        + bank('1B', 'At the club', cards)
        + rubric('b', 'Choose the action.', 'Какое действие подходит к описанию?')
        + ex_select(ids, [('Move it along the floor with your hands.', 'roll', ['roll', 'throw', 'kick'], ''),
                           ('Use your foot.', 'kick', ['bounce', 'kick', 'catch'], ''),
                           ('Stop it with both hands.', 'catch', ['throw', 'roll', 'catch'], '')]))

    dialogue = [('f', 'Hi, Ben! Can you catch a ball?'),
                ('m', 'No, I can’t. Not yet.'),
                ('f', 'That’s OK. Can you roll it to me?'),
                ('m', 'Yes, I can. Look!'),
                ('f', 'Well done! Now can you bounce it three times?'),
                ('m', 'I can bounce it twice. One, two!'),
                ('f', 'Great! Let’s try a new game. Roll the ball between the cones.'),
                ('m', 'Can I play with Lily?'),
                ('f', 'Of course. Lily, can you be Ben’s partner?')]
    add('listen', 'Listening', 'Ben’s first day', '8 min',
        task([('Listen once. How does Mia help Ben?', 'Сначала уловите главное. Как Миа помогает Бену?'),
              ('Listen again for the actions and numbers.', 'Во второй раз обратите внимание на действия и числа.')])
        + listening('an2-club', dialogue, 'A game for Ben', names={'f': 'Mia', 'm': 'Ben'})
        + deck('What did you hear?', [
            mc(ids('m'), 'What does Mia do when Ben says no?', ['She tries a different activity.', 'She ends the lesson.', 'She asks him to run.']),
            mc(ids('m'), 'How many times can Ben bounce the ball?', ['Three times', 'Twice', 'Once'], 1),
            mc(ids('m'), 'What is the new game?', ['Kick the ball.', 'Catch the ball.', 'Roll it between the cones.'], 2)]))

    add('grammar', 'Grammar', 'What can Ben do?', '10 min',
        reading('Can + action', 'Одна форма для всех. После can ставим глагол без to и без окончания -s.',
                ['I can roll the ball. He can roll it too.', 'Ben can’t catch it yet. Yet = пока.',
                 'Can Ben bounce it? Yes, he can. Can he catch it? No, he can’t.'])
        + rubric('a', 'Choose the right form.', 'Выберите форму. Затем произнесите предложение целиком.')
        + ex_select(ids, [('She can', 'throw', ['throws', 'to throw', 'throw'], 'the ball.'),
                           ('', 'Can', ['Does', 'Can', 'Is'], 'you catch it?'),
                           ('Can Ben roll it? Yes, he', 'can', ['does', 'can', 'is'], '.'),
                           ('Ben', "can’t", ['can', 'can’t'], 'catch it yet.'),
                           ('Can Lily help? Yes,', 'she can', ['she can', 'can she', 'she does'], '.')])
        + rubric('b', 'Make a question and a negative sentence.', 'Впишите пропущенное слово в каждом предложении.')
        + ex_gaps(ids, [('', ['Can', 'can'], 'he bounce the ball twice?'),
                        ('No, I', ["can’t", "can't", 'cannot'], 'catch it yet.')]))

    add('sound', 'Pronunciation', 'Listen for the answer', '4 min',
        listening('an2-echo', [('f', 'I can roll it.'), ('m', 'Yes, I can.'),
                                ('f', 'I can’t catch it yet.'), ('m', 'No, I can’t.')], 'Can or can’t?')
        + rubric('a', 'Echo the four lines. Now give your own short answers.', 'В I can roll it выделите roll. В коротких ответах выделите can или can’t. Затем ответьте на вопросы преподавателя.'))

    add('read', 'Reading', 'A game for two', '7 min',
        reading('Mia’s notebook', 'Choose a game both children can play today.',
                ['Ben can roll a ball and bounce it twice. He can’t catch it yet.',
                 'Lily can catch and throw a ball. She can roll it too. She can’t bounce it yet.',
                 'Game A: Throw and catch. Game B: Roll between two cones. Game C: Bounce five times.'])
        + deck('Choose and explain', [
            mc(ids('m'), 'Which game works for both children?', ['Game A', 'Game B', 'Game C'], 1),
            mc(ids('m'), 'Why is Game A difficult for Ben?', ['He can’t catch yet.', 'He can’t roll yet.', 'He has no partner.'])])
        + lines(ids, ['They can both…']))

    add('talk', 'Speaking', 'You are the coach', '12 min',
        task([('Ask your teacher to play a new child. Find out about three skills.', 'Преподаватель играет новичка. Задайте три вопроса с Can you…?'),
              ('Choose a game. Give two instructions and some praise.', 'Выберите игру по ответам. Дайте две команды и похвалите ребёнка.'),
              ('Change roles. This time say no twice.', 'Поменяйтесь ролями. Дважды ответьте отрицательно. Как тренер изменит игру?')])
        + reading('Useful phrases', 'Use the prompts, then try without them.',
                  ['Can you …? Show me, please.', 'That’s OK. Let’s try something else.', 'Well done! Can you do it again?'])
        + lines(ids, ['My first question…', 'Let’s…', 'My words of encouragement…']))
    add('review', 'Reflection', 'One small win', '6 min',
        selfcheck(ids, [('I can ask about a skill.', 'Могу спросить, что человек умеет.'),
                        ('I can explain a game.', 'Могу объяснить игру.'),
                        ('I can encourage a beginner.', 'Могу поддержать новичка.')]))
    add('hw-prep', 'Homework', 'My mini training plan', '10 min',
        rubric('a', 'Choose the correct word.', 'Повторите правило.')
        + ex_select(ids, [('My partner can', 'kick', ['kicks', 'kick', 'to kick'], 'the ball.'),
                           ('Can they catch it? No,', 'they can’t', ['they can’t', 'they don’t'], '.')])
        + rubric('b', 'Write a six-line mini lesson. Read it aloud.', 'Придумайте мини-тренировку для вымышленного новичка. Напишите шесть реплик и прочитайте их вслух.')
        + lines(ids, ['Coach: Can you…?', 'Child: No,…', 'Coach: That’s OK. Can you…?', 'Child: Yes,…', 'Coach: Let’s…', 'Coach: Well done! …'])
        + send_box())
    case = dict(bad=[('She can catches it.', 'She can catch it.'), ('Can he to roll it?', 'Can he roll it?'),
                     ('Yes, I do can.', 'Yes, I can.')],
                ok=['They can throw.', 'Can you kick it?', 'No, I can’t.', 'Let’s try again.'])
    add('games', 'Games', 'Play and review', 'Bonus', games_block(lid, [(c[0], c[2]) for c in cards], case))
    data, html = lesson(meta, {}, secs, '1B · At the club', 'Help Mia find a game for two new partners.',
                        ['A2', 'Coaching', '60 min'])
    return [(data, html, vocab_of(cards))]
