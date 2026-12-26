"""One follow-up per active profile. Each block contains a header, lead-in,
glossary, dialogue, listening checks, reading, comprehension, grammar,
practice, speaking task and homework. The first choice is the key before kit shuffles.
"""
import re

from kit import (Ids, bank, deck, ex_select, games_block, lesson, lines,
                 listening, mc, reading, rubric, section, send_box, vocab_of, ex_gaps, ex_order, say_list,
                 e, easy, ex_lines, ex_listen_pick, intro, selfcheck)
import flex
from kit import EMOJI


TASKS = {row[0]:row[1:] for row in (line.split('|') for line in """ksenia|After a past reporting verb, is often becomes was and did + verb becomes had + past participle. A subject question keeps its order. Who called? → He asked who had called.|What worries the caller?|He asked where I [was].~be, past|She asked if I had [seen] Dan.~see|I asked why the light was on|What makes a sound frightening?|What would you ask the caretaker first?|When would you publish an incomplete story?|You heard two knocks at 7:20 near the exit. Reveal the location only if asked.|You have a log showing a delivery at 7:19. Ask about place, time and number. Report both questions.|The driver used a different entrance. Change your report and ask one more question.|Did you hear anything else?|She asked if I had heard anything else.
alexey|В отрицании тоже убираем s. It doesn’t go to the station. Для you используй do. Do you take the bus? Скажи сначала ответ, затем задай вопрос о времени.|Which bus does Alex need?|Bus ten [leaves] at four.~leave|Does it [stop] here?~stop|What time does it leave|Do you take the bus?|What time do you leave home?|Do you like early trains?|You have £4. You need to arrive by 4:45. Ask about buses 7 and 8.|Bus 7 arrives at 4:35 and costs £4. Bus 8 arrives at 4:50 and costs £2. Ask about the time limit.|The train now leaves at 5:20. Choose the cheaper bus. Ask for a ticket and check your change.|What time does it leave?|It leaves at four fifteen.
iola|Check the meaning. Is there a choice? If yes, say don’t have to. Is it against the rules? Use mustn’t. With he or she use has to, but in questions use Does she have to …?|Can Jack take the camera home?|She [has] to sign the form.~have|You must [bring] it back.~bring|We do not have to pay|What would you never lend?|Should students pay for old damage?|How could you prove a return without a phone?|You need a camera for Saturday. You cannot pay a deposit. Ask which rules are flexible.|Weekend loans are possible for tripods only. A camera must stay at school. Offer a Friday slot or another object.|A teacher offers to supervise a Saturday shoot at school. Rewrite the booking without breaking a rule.|Do I have to pay a deposit?|No, but you must sign here.
zakhar-mikhail|Choose by intention. Are you criticising, offering an alternative or admitting uncertainty? Could have does not guarantee success. Compare could have tested with would have won. In speech, have often sounds like /əv/.|Which criticism does Dan make without demanding a new winner?|They should have [given] both figures.~give|Film B might have [lost] viewers.~lose|We could have tested both versions|Should a two-minute film compete with a feature?|What is a fair minimum sample and who sets it?|Should a platform reveal a rule that creators can exploit?|You represent Film A. You have a written guarantee that published scoring rules cannot change after launch. Ask what remedy B wants.|You represent Film B. You want access to new viewers, not a trophy. Ask what A was guaranteed. Agree on the last slot.|The slot can now be split, but only one film can be shown to returning users. Trade roles. Present one compromise and one unresolved risk.|What should we have disclosed?|A larger sample might have changed the result.""".splitlines())}
CONTEXT = {row[0]:row[1:] for row in (line.split('|') for line in """ksenia|The _ is still on the phone.|Listen to the _ again.|I heard a _ at the door.|The school _ has the keys.|We are broadcasting _ right now.|Check the _ to see exactly when the file was saved.
alexey|Wait at the _ for bus ten.|My train is at the train _.|One _ to London, please.|What time does it _ from here?|When do we _ at the station?|The train is gone. I am _.
iola|May I _ your camera for a day?|Can you _ me your tripod?|You get your _ back after the loan.|Check the screen for _.|Please _ the camera by six.|The book was due yesterday. It is _.
zakhar-mikhail|The latest _ puts Film A first.|A preference for familiar names may introduce _.|The home page gave the film more _.|The percentage who finish is the _.|The minimum qualifying score is the _.|A director who disputes the decision can file an _.""".splitlines())}

def std_format(secs, prefix, topic, level, words, contexts, practice, correct, wrong, model, explanation, starter, basic, lang):
    """Привести короткий урок к формату полных уроков (kit.std): карта и цели, правило Grammar Easy, аукцион ошибок,
    письмо, рефлексия с самопроверкой, домашка из двух частей. Старые поля не переименовываются."""
    ids = Ids(prefix + '-std')  # отдельные id: ответы в старых полях не сдвигаются
    used = ', '.join(w for w, _ in words[:3])
    rename = {'voice': 'Pronunciation', 'review': 'Reflection', 'hw-prep': 'Homework: grammar'}
    cans = [('I can understand the conversation', 'понять разговор'), ('I can use the six new expressions', 'использовать шесть новых выражений'),
            ('I can use today\'s grammar: ' + e(topic), 'использовать грамматику урока'), ('I can give my opinion and ask a question', 'высказать мнение и задать вопрос')]
    aims = '<div class="aims"><b>In this lesson you will…</b><ul>%s</ul></div>' % ''.join('<li>%s</li>' % x for x in [
        'understand a conversation and a text', 'use six new expressions: ' + e(used) + '…', 'practise: ' + e(topic), 'speak and write about the topic'])

    def before_end(html, extra):
        at = html.rindex('</section>')
        return html[:at] + extra + '\n' + html[at:]

    for n, (sid, label, html) in enumerate(secs):
        key = sid[len(prefix) + 1:]
        if key == 'start':
            at = html.index('</span></div>') + len('</span></div>')
            html = html[:at] + '\n    @ROUTE@' + aims + html[at:]
        elif key == 'grammar':
            old = re.search(r'<div class="reading"><h3>%s</h3>.*?</div>' % re.escape(e(topic)), html, re.S)
            rule = easy(e(topic), e(explanation), [], [('✅', c) for c in correct[:3]],
                        [(w, c, '') for w, c in list(zip(wrong, correct))[:3]])
            rule = rule.replace('<b>Формула-конструктор</b>', '<b>Запомни</b>')
            if old:
                html = html[:old.start()] + flex.reveal('📘 The rule · Правило', rule, opened=True) + html[old.end():]
        elif key == 'review':
            html = before_end(html, selfcheck(ids, cans)
                              + rubric('c', 'Your learning journal: two or three sentences about today.', 'Дневник: о сегодняшнем уроке.')
                              + lines(ids, ['Today I learned…', 'Next time I will…']) + send_box())
        elif key == 'hw-prep':
            html = before_end(html, rubric('b', 'Grammar. Write the correct form.', 'Грамматика: впишите нужную форму.')
                              + ex_gaps(ids, [(x[0], x[1], x[3], ' / '.join(x[2])) for x in practice])
                              + rubric('c', 'Put the words in order.', 'Соберите предложения.')
                              + ex_order(ids, [(c.split()[1::2] + c.split()[0::2], c) for c in correct[:2]]) + send_box())
        if key in rename:
            html = html.replace('data-label="%s"' % e(label), 'data-label="%s"' % rename[key], 1)
            label = rename[key]
        secs[n] = (sid, label, html)

    def new(key, label, heading, duration, body):
        sid = prefix + '-' + key
        secs.append((sid, label, section(sid, label, heading, duration, body)))

    mixed = [(wrong[i] if i % 2 == 0 else correct[i], i % 2 == 1) for i in range(len(correct))] + [(model, True)]
    fixes = ''.join('<li><s>%s</s> → <b>%s</b></li>' % (e(wrong[i]), e(correct[i])) for i in range(0, len(correct), 2))
    new('mix', 'Accuracy', 'Error auction', '3 min' if starter else '8 min',
        rubric('a', 'Right or wrong? Bet 1–3 coins: the surer you are, the more you bet.', 'Аукцион ошибок: верно или нет? Ставка 1–3 монеты.')
        + flex.auction(ids, mixed) + flex.reveal('✅ Answers · Ответы', '<ul>%s</ul>' % fixes))
    new('writing', 'Writing', 'your own words', '3 min' if starter else '10 min',
        rubric('a', lang('Напиши 3–4 коротких предложения о теме урока. Используй два новых слова.',
                         'Write 6–8 sentences: your answer to the first question. Use today\'s grammar and three new words.'),
               '' if basic else 'Напишите 6–8 предложений: ответ на первый вопрос урока с новой грамматикой и тремя словами.')
        + reading('Model', 'Look at the form, then write your own.', correct[:2])
        + lines(ids, ['I think…', 'For example, …', '…', '…']) + send_box())
    six = [w for w, _ in words]
    pick = lambda i: [six[i], six[(i + 2) % 6], six[(i + 4) % 6]]
    new('hw-words', 'Homework: words', 'words', '10 min',
        intro('📚', 'Homework, part 1 of 2: words.', '10 minutes', 'Домашнее задание, часть 1: слова. Потом — «Далее».')
        + rubric('a', 'Which word is it?', 'Какое это слово?') + ex_select(ids, [(r + ' →', w, pick(i), '') for i, (w, r) in enumerate(words)])
        + rubric('b', 'Press 🔊. Choose what you hear.', 'Нажмите 🔊 и выберите, что прозвучало.')
        + ex_listen_pick(ids, [(six[i], six[i], pick(i)) for i in (1, 3, 5)])
        + rubric('c', 'Complete the sentences.', 'Вставьте слово.')
        + ex_gaps(ids, [(contexts[i].split('_')[0].strip(), six[i], contexts[i].split('_')[1].strip(), words[i][1]) for i in (0, 2, 5)]))


def build_one(block, tag='next', date='2027-01-11'):
    (head, warm, lexicon, script, heard, article, read, rule, drills,
     speaking, homework) = block.strip().splitlines()
    owner, code, level, title = head.split('|')
    lid = owner + '-next-'+code.lower()
    prefix = tag + '-' + owner
    ids = Ids(prefix)
    starter = level == 'A0'
    basic = level.startswith('A')
    advanced = level == 'B2'
    fair = owner == 'pelageya' and tag == 'next'
    first, second, *turns = script.split('|')
    topic, explanation, example = rule.split('|')
    mission, support, phrases = speaking.split('|')
    words = [tuple(w.split(':')) for w in lexicon.split(';')]
    contexts = CONTEXT[owner]
    cards = [(w, '', r, line.replace('_',w), '') for (w,r),line in zip(words,contexts)]
    meta = dict(id=lid, owner=owner, code=code, title=title, level=level,
                category=title, minutes='90 min' if advanced else '60 min',
                grammar=topic, date=date, draft=False,
                hwSection=prefix + '-hw-words',
                gvp=dict(g=topic, v=', '.join(w for w, _ in words),
                         p='Sentence stress and rhythm in dialogue'))
    if owner == 'zakhar-mikhail':
        meta['privateLive'] = True
    secs = []

    def add(key, label, heading, duration, body):
        times = dict(start=(4,2),words=(5,2),listen=(6,3),read=(6,2),grammar=(6,2),review=(4,2))
        if key in times:
            duration = mins(*times[key])
        if key == 'talk':
            duration = 'Bonus · 2 min' if starter else 'Bonus · 12 min'
        if owner == 'pelageya':
            duration = {'start':'3 min','words':'4 min','listen':'5 min','read':'4 min','discuss':'3 min','retry':'5 min'}.get(key,duration)
        if key in (('start','words') if starter else ('start','voice','talk','lab','mission','discuss')) and 'Bonus' not in duration:
            duration = str(int(duration.split()[0])-1)+' min'
        if advanced:
            extra = dict(listen=3, read=4, grammar=3, lab=3, discuss=6, mission=5, retry=6)
            if key in extra:
                duration = str(int(duration.split()[0])+extra[key])+' min'
        sid = prefix + '-' + key
        secs.append((sid, label, section(sid, label, heading, duration, body)))

    def quiz(raw):
        questions = []
        for row in raw.split(' / '):
            q, *choices = row.split('~')
            questions.append(mc(ids('q'), q, choices))
        return deck('Check your answers', questions)

    def mins(n, short):
        return str(short if starter else n) + ' min'

    focus, gist, *_ = TASKS[owner]
    add('start', 'Lead-in', 'First thoughts', mins(5, 2),
        reading(title, 'Сначала ответьте устно.' if basic else 'Take a minute. Explain your first impression.', [warm])
        + rubric('b','Try once. Save your first answer for the end.', 'Скажи как умеешь. В конце сравни с первым ответом.' if basic else '')
        + lines(ids, ['Мой ответ…' if basic else 'My first idea…']))
    vocab_test = [(r, w, [w, words[(i+1) % len(words)][0], words[(i+3) % len(words)][0]], '')
                  for i, (w, r) in enumerate(words)]
    add('words', 'Vocabulary', 'Six useful expressions', mins(8, 4),
        rubric('a', 'Listen and repeat. Turn the cards over.', 'Послушайте и повторите. Нажмите на карточку для перевода.')
        + bank(code, title, cards)
        + rubric('b', 'Choose the English expression.', 'Подберите английский вариант.')
        + ex_select(ids, vocab_test[::2]+vocab_test[1::2])
        + ('' if starter else rubric('c', 'Use two expressions in one sentence. Ask a partner to change one detail.',
                                    'Используйте два выражения. Попросите собеседника изменить одну деталь.')))
    audio = [('fm'[i % 2], turn) for i, turn in enumerate(turns)]
    add('listen', 'Listening', first + ' &amp; ' + second, mins(9, 4),
        rubric('a', 'Listen once without the text. Then listen again for details.',
               'Послушайте без текста. Затем проверьте детали при втором прослушивании.')
        + reading('First listen', 'Сначала ответь на один вопрос.' if basic else 'Compare your first impression before listening for details.', [gist])
        + listening(prefix + '-audio', audio, title, names={'f': first, 'm': second})
        + quiz(heard)
        + rubric('b', 'Repeat the last two lines with the same rhythm. Swap roles.', 'Повторите последние две реплики в том же ритме. Поменяйтесь ролями.'))
    practice, correct, wrong = [], [], []
    for row in drills.split(' / '):
        before, choice = row.split('[')
        options, after = choice.split(']')
        a, b = options.split('/')
        practice.append((before.strip(), a, [a, b], after.strip()))
        correct.append(before + a + after)
        wrong.append(before + b + after)
    add('grammar', 'Grammar', topic, mins(10, 4),
        reading('Notice', 'Чем отличаются две фразы?' if basic else 'Spot the change. Explain how it affects meaning.', [correct[0], correct[1]])
        + reading(topic, explanation, [example, focus])
        + (reading('Запомни три шага', 'Выбери группу, найди признак и назови победителя.', ['£1, £4, £9 → cheap → The star is the cheapest.', 'Не добавляй most к слову с окончанием -est. Скажи the cheapest или the most expensive.', 'Что дороже торта? Что дороже всего? Задай оба вопроса продавцу.']) if fair else '')
        + rubric('a', 'Choose the form. Read the whole line aloud.', 'Выберите вариант и прочитайте фразу целиком.')
        + ex_select(ids, practice))
    def reveal(label, body):
        return '<details><summary>' + label + '</summary>' + reading(label, '', body) + '</details>'

    z = Ids(prefix + '-plus')
    focus, gist, g1, g2, model, q1, q2, q3, arole, brole, twist, cue, reply = TASKS[owner]
    def lang(ru, en):
        return ru if basic else en
    def gap_item(raw):
        sentence, hint = raw.split('~')
        before, end = sentence.split('[')
        answer, after = end.split(']')
        return before.strip(), answer, after.strip(), hint
    chunks = model.split()
    tasks = []
    for i in [3,0,5,2,1,4]:
        before, after = contexts[i].split('_')
        word = words[i][0]
        tasks.append((before.strip(),word,[word,words[(i+2)%6][0],words[(i+3)%6][0]],after.strip()))
    add('lex','Word practice','Use the words', '2 min' if starter else '5 min',
        rubric('a','Choose the missing word.',lang('Выбери слово. Прочитай фразу целиком.',''))
        + ex_select(z,tasks)
        + ('' if starter else rubric('b','Now write the words from memory.',lang('Вспомни слова без вариантов. Остальные строки можно оставить на повторение.',''))
           + ex_gaps(z,[(contexts[i].split('_')[0].strip(),words[i][0],contexts[i].split('_')[1].strip(),words[i][1]) for i in [4,1,3]]))
        + reading('Your turn',lang('Закрой слова. Учитель угадывает. Потом поменяйтесь ролями.', 'Describe a word without naming it. Swap and use the answer in a new sentence.'),
                  ['Tea or coffee? • With milk?'] if starter else ['I wear it around my neck. What is it?', 'You can win it. What is it?', 'Now choose another word. Give two clues.'] if fair else [contexts[0].replace('_',words[0][0]),contexts[2].replace('_',words[2][0])]))
    add('lab', 'Grammar practice', topic, mins(6,2),
        reading('Look again', lang('Найди отличие. Объясни выбор, затем открой подсказку.', 'Find the difference. Explain your choice before opening the hint.'), [correct[0], correct[1]])
        + reveal('Hint · Подсказка',[focus])
        + rubric('a','Complete both lines.', 'Впиши пропуски. Можно сначала сказать вслух.' if basic else '')
        + ex_gaps(z,[gap_item(g1),gap_item(g2)])
        + rubric('b','Build the sentence. Change one detail.', 'Собери фразу. Замени одно слово.' if basic else '')
        + ex_order(z, [(chunks[2::3]+chunks[1::3]+chunks[::3],model)])
        + ('' if starter else rubric('c','Cover the examples. Rebuild the missing parts from memory.',lang('Закрой примеры. Вспомни формы без списка вариантов.',''))
           + ex_gaps(z,[(left,answer,right) for left,answer,options,right in practice[1::2]]))
        + reveal('Check · Ответы',[row.replace('[','').replace(']','').split('~')[0] for row in (g1,g2)]+[model]+([] if starter else correct[1::2])))
    add('voice','Useful language','Listen, change, reply',mins(4,2),
        rubric('a','Listen. Stress the key word. Say it again without looking.',lang('Послушай и повтори. Выдели голосом важное слово.',''))
        + say_list([(cue,cue),(reply,reply)])
        + reading('Try it',lang('Выберите одну реплику. Учитель меняет слово, ученик отвечает. Поменяйтесь ролями.', 'Use one line in a short exchange. Your partner must ask for clarification. Reverse roles and paraphrase.'),[phrases])
        + lines(z,[lang('Моя фраза…','A phrase I want to try…')]))
    add('discuss','Discussion','What about you?',mins(5,2),
        reading('Choose one', 'Ответь одним словом или фразой. Теперь спроси учителя.' if starter else lang('Выбери вопрос. Ответь, приведи пример и спроси And you?', 'Choose a question. Give an example, then invite a different view.'),
            [q1,q2,q3])
        + ('' if starter else reading('One more round',lang('Ещё вопросы на выбор.', 'Choose a different angle.'),
             ['Who would you buy a present for?', 'Is the most expensive gift always the best?', 'What can you buy for £5 at this fair?'] if fair else
             ['What about you?', 'What else do you need?', 'Can you show me another way?'] if basic else
             ['Whose perspective is missing?', 'What would be a convincing counterexample?', 'Which detail could you remove without changing your decision?'] if advanced else
             ['Which part of the story surprised you?', 'What would you ask '+first+'?', 'How would you change the ending?']))
        + ('' if starter else reading('Follow up',lang('Задай ещё один вопрос по ответу.', 'Summarise the answer before challenging it.'),
            ['Why? • Can you show me? • And you?' if basic else 'What evidence would reverse your position? • What assumption are we making?' if advanced else 'What happened next? • Could you give me an example? • Would that always work?'])))
    if advanced and tag == 'next':
        add('panel','Debate cards','Who wins under your rule?', 'Bonus · 10 min',
            reading('Cross-examination','Choose three. Give a figure, a counterexample and one concession. Then defend the other side.',[
                'Would you count someone who watched 39 minutes out of 40 as a failure?',
                'What could a director do to game your preferred measure?',
                'Which film would you recommend to a stranger with five minutes to spare?',
                'Would you accept the same rule if it cost your own film the prize?',
                'Should the platform have tested audience preferences before the vote?',
                'How might a minimum of 100 starts disadvantage a new director?',
                'Should an appeal change the award or only the wording of the announcement?',
                'What data would you refuse to collect even if it improved the ranking?'])
            + reveal('Check your numbers',['A • 18/20 = 90% of starts, 18/200 = 9% of recommendations. B • 800/1000 = 80% of starts, 800/1250 = 64% of recommendations. Neither comparison controls for audience selection.']))
    add('mission','Pair task','Find out and agree',mins(7,3),
        reading('A + B',lang('Ученик — A, учитель — B. По очереди посмотрите свою карточку и закройте её. Спросите друг друга о том, чего не знаете.', 'Work with a partner or your teacher. Read only your own card and close it. Ask for the missing information. On a shared screen, take turns looking away.'),[
            'Сделайте заказ и проверьте его.' if starter else lang('Договоритесь и повторите решение вслух.', 'Agree on one answer. Explain which detail from your partner changed your first idea.')])
        + reveal('A',[arole]) + reveal('B',[brole])
        + (reveal('Проверка после покупки', ['A cake and a star cost £5. You have £1 left.','После замены торта на книгу проверь сдачу ещё раз.']) if fair else '')
        + lines(z,[lang('Что мы решили…','We agreed that…')]))
    add('retry','Feedback','Try again',mins(7,3),
        reading('First attempt', lang('Повтори удачную реплику. Вместе с учителем исправь одну фразу.', 'First check that you understood each other. Quote one useful line, then repair one unclear sentence together.'),[cue,reply])
        + reading('New situation',lang('Поменяйтесь ролями. Сыграйте ещё раз без подсказок.', 'Swap roles. Hide your notes. Repeat the task with this change.'),[twist])
        + (reveal('Сверь сдачу после диалога', ['A book and a star cost £4. You have £2 left.']) if fair else '')
        + lines(z,[lang('Теперь я могу сказать…','My improved line…')])
        + rubric('c','Check',lang('Получилось спросить, понять ответ и ответить самому? Повтори трудную часть.', 'Award one point each for a real question, an accurate paraphrase and a clear outcome. Repeat any missing move.')))
    extension = ('Which claim is least well supported? Suggest a second explanation and one way to test it.'
                 if advanced else 'Which detail matters most? Quote the line and explain your choice.')
    add('read', 'Reading', 'A closer look', mins(8, 3),
        reading(title, 'Найдите в тексте подсказки к ответам.' if basic else 'Use the text to check your assumptions.', article.split(' // '))
        + quiz(read) + ('' if basic else rubric('c', extension) + lines(ids, ['Evidence…', 'My interpretation…'])))
    add('talk', 'Speaking', 'Your turn', mins(12, 5),
        reading('Role play', support, [mission])
        + reading('Useful language', 'Опоры для ответа' if basic else 'Try a second round without these prompts.', [phrases])
        + lines(ids, ['My words…'] if starter else ['Opening…', 'My partner’s idea…', 'Our decision…']))
    add('review', 'Review', 'One last check', mins(8, 3),
        rubric('a', 'Find and correct both mistakes.', 'Найдите и исправьте две ошибки.')
        + reading('Repair the sentences', topic, [wrong[0], wrong[2]])
        + lines(ids, ['1…', '2…'])
        + '<details><summary>Check · Сверить ответы</summary>'
        + reading('Key', topic, [correct[0], correct[2]]) + '</details>'
        + rubric('b', 'Return to the opening question. Use two new words.', 'Снова ответьте на первый вопрос с двумя новыми словами.'))
    add('hw-prep', 'Homework', 'After class', '5 min' if starter else '15 min',
        reading(title, topic, [homework, focus])
        + rubric('a','Next lesson, share your answer and ask one question.', 'Покажи работу на следующем занятии и задай вопрос.' if basic else '')
        + lines(ids, ['1…', '2…'] if starter else ['Opening…', 'Details…', 'Example…', 'Ending…'])
        + send_box())
    case = dict(bad=list(zip(wrong[:3], correct[:3])), ok=correct)
    add('games', 'Games', 'Play and review', 'Bonus', games_block(lid, words, case))
    if owner == 'olya':  # урок уже почти пройден — оставлен как был, без перестройки
        meta['hwSection'] = prefix + '-hw-prep'
        old = 'start bridge words lex listen read grammar lab voice fair discuss mission retry review panel talk shop challenge magic games hw-prep'.split()
        secs.sort(key=lambda item:old.index(item[0][len(prefix)+1:]))
    else:
        std_format(secs, prefix, topic, level, words, contexts, practice, correct, wrong, model, explanation, starter, basic, lang)
        route = ('start bridge listen words lex grammar lab read mix voice fair discuss mission shop challenge magic '
                 'talk retry panel writing review hw-words hw-prep games').split()
        secs.sort(key=lambda item:route.index(item[0][len(prefix)+1:]))
        plan = [(EMOJI.get(lab, '⭐'), re.search(r'<h2>(.*?)</h2>', body).group(1)) for _, lab, body in secs
                if not lab.startswith('Homework') and lab != 'Games']
        secs[0] = (secs[0][0], secs[0][1], secs[0][2].replace('@ROUTE@', flex.route(plan)))
        if not starter:
            meta['minutes'] = '90 min' if advanced else '75–90 min'
    data, html = lesson(meta, {}, secs, code + ' · Iris School', warm, [level, topic, meta['minutes']])
    return data, html, vocab_of(cards)


def build():
    return [build_one(block) for block in UNITS.strip().split('\n###\n')]


UNITS = """
ksenia|5A|B1|The Voice Behind the Door
Last time two witnesses described a suitcase differently. Now someone calls about a sound behind a locked studio door. What would you ask before writing a report?
caller:звонящий;recording:запись;knock:стук;caretaker:смотритель;live:в прямом эфире;timestamp:отметка времени
Nora|Dan|A caller says she heard three knocks during our live show. Did you hear them too?|Yes, but I was in the control room. What exactly did she ask?|She asked whether anyone was inside Studio Two.|What did you tell her?|I said I didn’t know. Then she asked why the light was on.|The light comes on automatically at seven. When did she call?|At seven fifteen. She said the knocking stopped when the music started.|Let’s check the recording before we ask the caretaker to open the door.
Where was Dan?~In the control room~Outside the building~In Studio Two / What comes on automatically?~A light~A camera~A radio / When did the caller ring?~7:15~7:00~7:50 / What do they plan to check first?~The recording~The door~The street
Nora played the show again. At 7:12 she heard three knocks before the first song. She opened the original music file and heard exactly the same sound. The band had recorded the drummer knocking on a wooden box. // Dan was ready to close the case when the caretaker called. He had heard two knocks at 7:20, after the song ended. He was standing in the corridor and had no radio with him. // The team now had two reports. Only one matched the recording. Nora wrote down the times and called the caretaker back.
Where did the first three knocks come from?~A music file~A visitor~A window / How many knocks did the caretaker hear?~Two~Three~Four / What is still unknown?~The source of the later sound~The number of later knocks~The location of the caretaker
Reported questions|После asked вопрос превращается в часть рассказа. Сохрани where, why или when. Если в ответе ожидается yes или no, добавь if или whether. Дальше поставь подлежащее перед глаголом.|Where is Dan? → She asked where Dan was. Did you hear it? → She asked if I had heard it.
He asked where [I was/was I]. / She asked [whether/what] the door was locked. / He asked why she [had called/had she called]. / I asked what he had [heard/hear]. / Dan asked [when/that] the music started. / She asked if I [could/can to] help.
Record a 40-second radio update. Report two questions and distinguish the solved mystery from the open one.|Do not name a suspect. End by asking listeners for one precise detail.|The caller asked whether … • We still don’t know … • Could you confirm …?
Write a 90–110 word note for the next presenter. Include two reported questions, one exact time and one thing you cannot explain. Use three new words.
###
alexey|2A|A1|The Bus to the Station
The meeting is over. You have a coffee to go. It is four o’clock. Your train leaves at five. Bus or taxi?
bus stop:остановка;station:вокзал;ticket:билет;leave:отправляться;arrive:прибывать;late:поздно
Emma|Alex|Hi Alex. Are you at the bus stop?|Yes. Does bus six go to the station?|No. Take bus ten.|What time does it leave?|At four fifteen. It arrives at four forty.|Great. How much is a ticket?|Three pounds. You can pay on the bus.|Thanks. One ticket to the station, please.
Which bus goes to the station?~10~6~4 / When does it leave?~4:15~4:40~5:00 / How much is one ticket?~£3~£4~£10
Bus 10 • Café → Station • 4:15 → 4:40 • £3 // Bus 12 • Café → Station • 4:30 → 4:55 • £2 // Alex needs ten minutes to walk from the bus to the train. His train leaves at five. He has four pounds.
Which bus costs £2?~12~10~6 / Which bus gives Alex ten minutes to walk?~10~12~Both / How much money is left after bus 10?~£1~£2~£3
Present Simple • timetables|Для расписания используем Present Simple. Один автобус — The bus leaves. Несколько — Buses leave. В вопросе does уже показывает, что автобус один. После does оставляем leave без s.|It leaves at four. → Does it leave at four? → What time does it leave?
The bus [leaves/leave] at five. / Does it [go/goes] to the station? / What time [does/do] bus ten leave? / Two buses [stop/stops] here. / It doesn’t [stop/stops] here. / [Do/Does] you need a ticket?
Buy two tickets to the station. Ask about the time and the price. You have £6.|Сначала ты пассажир. Затем стань водителем и уточни количество билетов.|Does this bus go to …? • What time does it leave? • Two tickets, please.
Нарисуй расписание двух автобусов. Напиши диалог из шести реплик. Спроси время отправления и цену. Назови автобус, на котором успеешь к пяти.
###
iola|5A|B1|The Library of Things
Last time you tested a refill station. Now your school wants to reduce waste by lending things. Would you lend your favourite headphones to a stranger?
borrow:брать на время;lend:давать на время;deposit:залог;damage:повреждение;return:возвращать;overdue:просроченный
Ruby|Jack|The school bought six cameras for the film club. They sit in a cupboard most days.|Could we lend them to other students?|Yes, but everyone must sign the form first. We need to know who has each camera.|Do we have to pay a deposit?|No, you don’t have to pay anything. But you mustn’t take the cameras home.|What if I need to film a sunset?|You can stay in the school garden until six. You should book a place in advance.|I’ll do that. Can I borrow a tripod too?
How many cameras are there?~Six~Two~Ten / What is required?~A signature~A deposit~A club ticket / Where can Jack film?~In the garden~At home~At the station / What is recommended?~Booking ahead~Buying a camera~Leaving at five
On Friday, Ruby found a camera on the desk. A small mark was visible on the screen. The return form said the camera was overdue by a day. Jack said he had returned it on Thursday, but nobody had signed the form. // Ruby checked a photo taken before the loan. The mark was already there. A teacher remembered locking the camera away on Thursday afternoon. She had forgotten to update the list. // On Monday the club introduced a new rule. Both people must check the equipment together. A photo is recommended, but students can also draw a picture of any damage.
Which evidence explains the mark?~An earlier photo~A new receipt~Jack’s drawing / Who forgot to update the list?~A teacher~Jack~Ruby / What is optional?~Taking a photo~Checking together~Following the rule
Rules and advice|Must и have to обозначают обязанность. Mustn’t означает запрет, а don’t have to оставляет выбор. Should даёт совет. После must и should используем глагол без to.|You must sign. You mustn’t take it home. You don’t have to pay. You should book early.
You must [check/to check] the screen. / It’s optional. You [don’t have to/mustn’t] take a photo. / It’s forbidden. You [mustn’t/don’t have to] leave it outside. / Does he [have/has] to sign? / Ruby [has/have] to check the list. / You should [return/returning] it today.
Design a lending desk for one new object. Write three rules, one piece of advice and one thing borrowers can choose.|A new student challenges the strictest rule. Explain it or change it.|You have to … because … • You don’t have to … • What happens if …?
Write an 80–100 word welcome notice for the lending desk. Use three new words, one rule, one ban and one optional action. Include one passive sentence from the previous lesson.
###
zakhar-mikhail|5D|B2|The Algorithm on Trial
Last time you priced eyewitness claims. Now a platform ranks films. Would you trust a chart if you knew exactly how it was calculated?
ranking:рейтинг;bias:предвзятость;exposure:охват;completion rate:доля полных просмотров;threshold:порог;appeal:апелляция
Jo|Dan|Our top film has a ninety percent completion rate. Why are the directors complaining?|Because only twenty people started it. Eighteen stayed until the end. The runner-up kept eight hundred viewers out of a thousand.|So the top film won under the published rules. We told everyone the percentage mattered.|We did. But we never mentioned that the first film was only two minutes long. The second lasted forty.|Are you suggesting we change the rules after the vote?|No. We should have published the running times alongside the scores. We could have created separate categories before the launch.|Suppose we had done that. Would the longer film have won?|We can’t know. A different category might have attracted a completely different audience.|Then let’s keep the award and give both directors a chance to appeal.|Provided we explain what an appeal can actually change.
How many viewers finished the short film?~18~20~90 / Why does Dan question the comparison?~The lengths and samples differ~The vote was cancelled~The figures were invented / What does Jo propose?~Keep the award and allow appeals~Remove both films~Repeat the vote immediately / Which outcome remains uncertain?~Who would have won under different rules~How long each film was~How many people clicked
At noon the festival published a second chart. Film A had been offered to 200 users and started by 20. Film B had been offered to 1,250 users and started by 1,000. The original chart counted only people who pressed play. // A designer then revealed how the audience had been selected. Film A appeared on the home page of new users, while Film B was recommended to people who had already saved similar films. Users were never assigned at random. // One director proposed ranking films by completed views per recommendation. That would give Film A 9 percent and Film B 64 percent. The editor objected that changing the denominator could not repair unequal exposure to interested viewers. // The team has one slot left on the home page. It can promote either film or run a small randomised test. The trophy has already been engraved.
What did the original chart exclude?~Users who never pressed play~Short films~Repeat visitors only / What is Film B’s completed views per recommendation?~64%~80%~90% / What could still distort the new chart?~Different audience interests~Identical running times~An empty home page / Which decision is still open?~How to use the last slot~Whether the trophy was engraved~Who directed Film A
Past modals • criticism and alternatives|Use should have + past participle for a missed responsibility. Could have describes an available alternative or a possibility. Might have marks an uncertain past possibility. Would have presents a predicted result under an imagined condition.|We should have disclosed the sample. We could have delayed the launch. A different audience might have voted differently. If we had reversed the rule, B would have won on these figures.
They should have [shown/show] the sample. / The team could [have/has] delayed the vote. / We might have [missed/miss] a warning. / If the rule had changed, B would have [won/win] on these figures. / They shouldn’t [have/to have] hidden the figures. / The films could have [been/be] grouped by length.
Hold a public hearing. One director challenges the chart, the other defends the published rule. Swap sides and issue a joint statement in 45 words.|Quote one number accurately, concede one point and distinguish a past mistake from a possible consequence.|We should have … • We could instead have … • It might have … • Had we known …
Write a 150–180 word appeal decision. Cite both denominators. Use three different past modals, acknowledge an objection and propose one change for next year.
"""
