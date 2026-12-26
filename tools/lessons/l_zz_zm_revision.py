"""Захар и Михаил, R1 «The Season Finale»: большой урок повторения всего пройденного (2A–6A).
Порядок: сначала вспомнить без подсказок (диагностика) → коротко разобрать только то, что не вышло →
вперемешку отработать → использовать в новом тексте, дебатах и письме → отложенное повторение дома."""
from kit import (Ids, bank, ex_gaps, ex_order, ex_select, games_block, lesson, lines, listening, mc, deck,
                 picker, phrases, reading, rubric, section, send_box, talk, vocab_of)

L = 'zakhar-mikhail-r1'
P = 'zmr1'


def build():
    ids = Ids(P)
    secs = []

    def add(key, label, title, mins, body):
        sid = '%s-%s' % (P, key)
        secs.append((sid, label, section(sid, label, title, mins, body)))

    def reveal(label, rows):
        return '<details><summary>%s</summary>%s</details>' % (label, reading(label, '', rows))

    def quiz(title, rows):
        return deck(title, [mc(ids('q'), r.split('~')[0], r.split('~')[1:]) for r in rows])

    add('start', 'Lead-in', 'Previously, on Iris School', '6 min',
        reading('No notes', 'Close everything. Two minutes, from memory.', [
            'You have leaked data, escaped a museum, sat in a press conference, judged an algorithm and lost eleven minutes of a live show.',
            'Which case do you remember best? Tell your partner what happened. Your partner adds one detail you forgot.'])
        + lines(ids, ['The case I remember…', 'The detail I had forgotten…']))

    add('diagnose', 'Diagnostic', 'What has stayed?', '10 min',
        rubric('a', 'Do all ten without looking anything up. Mistakes show what to work on today.', 'Десять заданий без подсказок: ошибки покажут, что повторить.')
        + ex_gaps(ids, [
            ('The footage', ['was deleted', 'had been deleted'], 'before anyone saw it.', 'delete, passive'),
            ('If we had checked the cable, the screen', ['would not have gone', "wouldn't have gone"], 'black.', 'not / go'),
            ('She', ["can't have seen", 'cannot have seen', "couldn't have seen"], 'the email. She was on a plane with no signal.', 'sure: no, see'),
            ('I still haven’t got used to', ['getting'], 'up at five.', 'get'),
            ('The stadium,', ['which'], 'opened in 1998, is being rebuilt.'),
            ('The coach denied', ['resting', 'having rested'], 'the player on purpose.', 'rest'),
            ('What we need', ['is'], 'a better handover.'),
            ('He suggested', ['looking', 'that we look', 'that we should look'], 'at the logs first.', 'look'),
            ('The advert made me', ['believe'], 'there were only two seats left.', 'believe'),
            ('Only later', ['did we realise', 'did we realize'], 'the cable had no label.', 'we / realise')])
        + reveal('Which block to repeat? · Что повторить', [
            'Items 1, 9 → Case file A (passive, make / let / get).',
            'Items 2, 3 → Case file B (conditionals, past modals, deduction).',
            'Items 4, 5, 6, 8 → Case file C (used to, relative clauses, reporting, verb patterns).',
            'Items 7, 10 → Case file D (cleft sentences, inversion, hedging).']))

    words = [('reliable', 'надёжный', 'Is the footage reliable?'), ('to back up', 'подтверждать', 'Nothing backs up his story.'),
             ('to persuade', 'убеждать', 'She persuaded us to wait.'), ('misleading', 'вводящий в заблуждение', 'The chart was misleading.'),
             ('a setback', 'неудача, препятствие', 'The injury was a serious setback.'), ('a pundit', 'комментатор-эксперт', 'Every pundit had an opinion.'),
             ('priceless', 'бесценный', 'The exhibit is priceless.'), ('loyal', 'верный, преданный', 'They are loyal supporters.'),
             ('a promotion', 'повышение', 'She got a promotion in May.'), ('bias', 'предвзятость', 'The sample shows a clear bias.'),
             ('threshold', 'порог', 'The film missed the threshold.'), ('oversight', 'недосмотр', 'It was an oversight, not sabotage.')]
    pics = {'to back up': '👍', 'to persuade': '🗣️', 'a setback': '🚧', 'a pundit': '🎙️', 'loyal': '🫶', 'a promotion': '📈'}
    cards = [(w, '', r, x, pics.get(w, '')) for w, r, x in words]
    core = lambda w: w.split(' ', 1)[1] if w.split(' ')[0] in ('a', 'to') else w
    add('words', 'Vocabulary', 'Twelve words from twelve cases', '10 min',
        rubric('a', 'Recall first: write the word from the Russian. Only then turn the cards.', 'Сначала вспомните и впишите, потом откройте карточки.')
        + ex_gaps(ids, [(r + ' →', [w, core(w)], '(%s…)' % core(w)[0]) for w, r, _ in words[1::2] + words[::2]], 16)
        + bank('R1', 'The Season Finale', cards)
        + rubric('b', 'Sort the twelve words into three groups of your own. Your partner guesses the rule.', 'Разделите слова на три группы по своему принципу; партнёр угадывает принцип.'))

    add('a', 'Grammar', 'Case file A: who did it?', '8 min',
        reading('Notice', 'What changes when the person disappears?', ['Somebody deleted the file. → The file was deleted.', 'They made him apologise. → He was made to apologise.'])
        + reveal('Rule · Правило', ['Passive: be + past participle. Reporting passive: He is said to have left.', 'make / let + object + verb; get / persuade + object + to + verb; be made to + verb.'])
        + rubric('a', 'Complete. Think about the form, then the meaning.')
        + ex_gaps(ids, [('The winner', ['will be announced'], 'on Friday.', 'announce'), ('He is said', ['to have left'], 'the club last year.', 'leave'),
                        ('The editor got the reporter', ['to check'], 'the figures.', 'check'), ('Nobody let us', ['see'], 'the sample.', 'see'),
                        ('She was made', ['to sign'], 'a second form.', 'sign')]))

    add('b', 'Grammar', 'Case file B: what if, and how sure?', '10 min',
        reading('Notice', 'Which sentence is about a fact we know, and which is a guess?', ['If we had tested it, we would know now.', 'They might have missed the warning.'])
        + reveal('Rule · Правило', ['Third: if + had done, would have done. Mixed: if + had done, would + verb now.', 'must / might / can’t have done = how sure we are about the past. should / could have done = criticism and missed options.'])
        + rubric('a', 'Choose. Explain each choice to your partner.')
        + ex_select(ids, [('If he had read the form, he', 'would know', ['would know', 'will know'], 'the rule now.'),
                          ('The door was locked from inside. Someone', 'must have been', ['must have been', 'should have been'], 'in there.'),
                          ('We', 'should have published', ['should have published', 'must have published'], 'both figures. It was our duty.'),
                          ('But for that message, we', 'would never have found', ['would never have found', 'had never found'], 'the fault.'),
                          ('I wish I', 'had asked', ['had asked', 'would ask'], 'about the warning in March.')]))

    add('c', 'Grammar', 'Case file C: who said what?', '8 min',
        reading('Notice', 'How does the reporting verb change the structure?', ['“I’ll pay.” → He offered to pay.', '“You broke it.” → He accused me of breaking it.'])
        + reveal('Rule · Правило', ['offer / refuse / promise + to; deny / suggest / admit + -ing; warn / advise + object + to; accuse of / apologise for + -ing.',
                                      'used to + verb = past habit; be / get used to + -ing = it is (becoming) normal. No “that” after a comma.'])
        + rubric('a', 'Report it or complete it.')
        + ex_gaps(ids, [('“Don’t touch the cable.” → She warned us', ['not to touch'], 'the cable.'), ('“I didn’t send it.” → He denied', ['sending it', 'having sent it'], '.'),
                        ('The curator', ['whose'], 'keys were missing has resigned.'), ('I’ll never forget', ['seeing'], 'the screen go black.', 'see'),
                        ('As a student I', ['used to train'], 'every day. Now I don’t.', 'train')])
        + rubric('b', 'Put the words in order.')
        + ex_order(ids, [(['of', 'accused', 'the figures', 'she', 'hiding', 'us'], 'She accused us of hiding the figures')]))

    add('d', 'Grammar', 'Case file D: make it count', '8 min',
        reading('Notice', 'Which version would you use in a speech? Why?', ['We noticed the rule only when it broke.', 'Only when it broke did we notice the rule.'])
        + reveal('Rule · Правило', ['Cleft: What we need is… / It was the timing that… Inversion: Never have I…, Not only did…, At no point was…',
                                      'Hedging: it appears that…, this may suggest…, to some extent…'])
        + rubric('a', 'Rewrite the key words.')
        + ex_gaps(ids, [('The cable caused it. → It was', ['the cable that', 'the cable which'], 'caused it.'), ('I have never seen this. → Never', ['have I seen'], 'this.'),
                        ('He lied and he hid the file. → Not only', ['did he lie'], ', he also hid the file.'), ('I want an apology. → What I want', ['is an apology'], '.'),
                        ('This proves bias. (soften) → This', ['may suggest', 'might suggest', 'appears to suggest', 'seems to suggest'], 'some bias.')]))

    turns = [
        'Before we close the season, I want us to agree on what we actually learned. It was the last case that changed my mind.',
        'The blackout? I thought you were convinced from the start that the cleaner was to blame.',
        'I was. Had I seen the warning earlier, I would never have said that out loud.',
        'To be fair, nobody showed it to you. It had been sent to someone who had already left.',
        'That is exactly my point. We are so used to looking for a person that we forget to look at the process.',
        'Some people must be held responsible, though. You can’t simply say that the system did it.',
        'Of course not. What I’m saying is that responsibility should be given before something breaks, not after.',
        'You said something similar about the ranking. You wanted both figures to be published from the beginning.',
        'And they should have been. Not only would it have been fairer, it would also have saved us a week of appeals.',
        'I’m not sure. The directors might have argued about the categories instead.',
        'Perhaps. At least they would have been arguing before the vote. Nobody likes being told the rules afterwards.',
        'What about the memory auction? Do you still trust your own eyes?',
        'Less than I used to. I remember being absolutely certain about the colour of a car, and then seeing the footage.',
        'You accused me of changing the recording.',
        'I did, and I apologise for doubting you. It appears that a leading question can do more than I thought.',
        'So if you had to give one piece of advice to someone joining us next season, what would it be?',
        'Ask who is missing from the data, and never let anyone rush you into a conclusion.',
        'That’s two pieces.',
        'Then it’s lucky that only the first one will be printed.']
    add('listen', 'Listening', 'The last conversation of the season', '12 min',
        rubric('a', 'Listen without the text. What has the speaker changed their mind about?', 'Первое прослушивание — только общий смысл.')
        + listening(P + '-audio', [('fm'[i % 2], t) for i, t in enumerate(turns)], 'Season finale', names={'f': 'Jo', 'm': 'Dan'})
        + rubric('b', 'Listen again for detail.')
        + quiz('Check your answers', ['What changed Jo’s mind about the cleaner?~The earlier warning~A confession~The director’s report',
                                      'When should responsibility be given?~Before something breaks~After an inquiry~Only when the public asks',
                                      'What would publishing both figures have saved?~A week of appeals~The trophy~The cost of a test',
                                      'What did Jo once accuse Dan of?~Changing a recording~Hiding the figures~Deleting a warning',
                                      'What is Jo’s first piece of advice?~Ask who is missing from the data~Never trust footage~Always name someone'])
        + rubric('c', 'Listen once more. Catch one passive, one past modal and one inversion. Say each sentence from memory.', 'Поймайте на слух по одной конструкции и повторите по памяти.'))

    add('read', 'Reading', 'The school yearbook', '6 min',
        reading('Draft entry', 'There are five mistakes in this draft. Find and correct them.', [
            'This season began with a data leak and was ended with a black screen. Never we have had so many appeals.',
            'The team, that had hardly worked together before, quickly got used to argue in English. What surprised us most it was how often the obvious answer was wrong.',
            'If we would have known that in October, we would have asked better questions.'])
        + lines(ids, ['1…', '2…', '3…', '4…', '5…'])
        + reveal('Check · Ответы', ['was ended → ended', 'Never we have had → Never have we had', 'The team, that → The team, which (who)', 'used to argue → used to arguing', 'What surprised us most it was → What surprised us most was', 'If we would have known → If we had known']))

    add('talk', 'Speaking', 'The final tribunal', '14 min',
        reading('Role play', 'One of you is the prosecutor, the other defends the team. Then swap.', [
            'Charge: “This team blames people too quickly.” Use evidence from at least three cases.'])
        + rubric('a', 'Win one point for each: a passive, a third or mixed conditional, a past modal, a reporting verb, an inversion, a hedge.', 'Очко за каждую конструкцию, использованную по делу.')
        + phrases(['It could be argued that…', 'Had we known…', 'At no point did…', 'The witness denied…', 'What this shows is…', 'You might have mentioned…'])
        + picker(['Which case would you decide differently now?', 'Who was treated most unfairly?', 'What should have been done on day one?',
                  'Which piece of evidence was the least reliable?', 'What are you still not sure about?'])
        + lines(ids, ['Opening claim…', 'Best point from the other side…', 'Verdict…']))

    add('write', 'Writing', 'One page for next season', '6 min',
        reading('Advice to a newcomer', 'Write 150–180 words.', ['Include: one regret, one thing you have got used to, one reported piece of advice, one emphatic sentence and three words from today.'])
        + lines(ids, ['What we did…', 'What I regret…', 'What I have got used to…', 'My advice…']))

    add('review', 'Review', 'Traffic lights', '4 min',
        rubric('a', 'Without scrolling up, say one sentence for each case file. Mark it: green, yellow or red.', 'Не прокручивая вверх: по фразе на каждый блок и цвет — зелёный, жёлтый или красный.')
        + lines(ids, ['A (passive, make / let / get)…', 'B (conditionals, modals)…', 'C (reporting, patterns)…', 'D (emphasis, hedging)…']))

    add('hw-prep', 'Homework', 'After the finale', '15 min',
        reading('Spaced review', 'Three short returns work better than one long one.', [
            'Tomorrow: redo the diagnostic without looking.', 'In three days: record a one-minute summary of one case with three structures from your red list.',
            'In a week: write the twelve words from memory, then check.'])
        + lines(ids, ['Diagnostic score…', 'My red list…'])
        + send_box())

    bad = [('Never we have seen this.', 'Never have we seen this.'), ('If we would have known, we would have waited.', 'If we had known, we would have waited.'),
           ('He denied to send it.', 'He denied sending it.')]
    add('games', 'Games', 'Play and review', 'Bonus',
        games_block(L, [(w, r) for w, r, _ in words], {'bad': bad, 'ok': [r for _, r in bad]}))

    meta = dict(id=L, owner='zakhar-mikhail', code='R1', title='The Season Finale', level='B2', category='Big revision', minutes='90 min',
                grammar='Big revision: passive, conditionals, past modals, reporting, emphasis', date='2027-01-25', draft=False, norev=True,
                privateLive=True, hwSection=P + '-hw-prep',
                gvp=dict(g='Passive, conditionals, past modals, reporting, verb patterns, cleft, inversion', v=', '.join(w for w, _, _ in words), p='Emphatic stress'))
    d, pane = lesson(meta, {}, secs, 'R1 · Iris School', 'Everything you have learned this season, in one last case.', ['B2', 'Big revision', '90 min'])
    return [(d, pane, vocab_of(cards))]
