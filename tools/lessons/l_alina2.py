"""1B · Skills and encouragement."""
from kit import (Ids, bank, deck, ex_gaps, ex_select, games_block, lesson,
                 lines, listening, mc, reading, rubric, selfcheck, send_box,
                 section, task, vocab_of)


def build():
    owner = 'alina-2'
    lid = owner + '-2'
    ids = Ids('an2b1')
    grammar = "must / have to · mustn’t vs don’t have to · should / could for suggestions"
    meta = dict(id=lid, owner=owner, code='1B', title='Can You Catch It?',
                level='B1', category='Coaching children', minutes='60 min',
                grammar=grammar, date='2026-12-15', draft=False, hwSection='an2-hw-prep',
                gvp=dict(g=grammar, v='inclusive coaching and giving feedback', p="stress in rules and suggestions"))
    secs = []

    def add(key, label, title, minutes, body):
        sid = 'an2-' + key
        secs.append((sid, label, section(sid, label, title, minutes, body)))

    add('start', 'Lead-in', 'One game, two problems', '5 min',
        reading('Can You Catch It?', 'You coach a group of twelve. You have ten minutes, two balls and six cones.',
                ['One child catches every ball and is getting bored. Another keeps missing and wants to sit out. Your assistant suggests a competition. Would you agree?',
                 'Give a reason. What would you like to know before you decide?'])
        + lines(ids, ['I would … because …', 'Before I decide, I need to know …']))

    cards = [
        ('sit out', 'choose not to take part', 'пропустить игру', 'May I sit out this round?', '🪑'),
        ('take turns', 'do something one after another', 'делать по очереди', 'Take turns being the leader.', '🔄'),
        ('pair up', 'form groups of two', 'разбиться на пары', 'Pair up with someone new.', '🤝'),
        ('leave out', 'exclude someone', 'оставить в стороне', 'We mustn’t leave anyone out.', '👥'),
        ('keep track of', 'record or follow something', 'вести учёт', 'Keep track of successful passes.', '📝'),
        ('adjust', 'change something slightly', 'подстроить', 'Adjust the distance after each round.', '📏'),
        ('under pressure', 'feeling stressed by expectations', 'под давлением', 'I make mistakes under pressure.', '⏳'),
        ('build confidence', 'help someone believe in their ability', 'укрепить уверенность', 'Small successes build confidence.', '⭐')]
    add('words', 'Vocabulary', 'What is happening on the court?', '7 min',
        rubric('a', 'Check the cards. Explain two expressions without translating them.')
        + bank('1B', 'Working with mixed abilities', cards)
        + ex_select(ids, [
            ('I need a break. Can I', 'sit out', ['sit out', 'leave out', 'pair up'], 'this round?'),
            ('If the task is too easy,', 'adjust', ['keep track of', 'adjust', 'sit out'], 'the distance.'),
            ('One player always leads. Let’s', 'take turns', ['leave out', 'take turns', 'build confidence'], 'instead.'),
            ('Use a chart to', 'keep track of', ['sit out', 'keep track of', 'pair up'], 'each team’s progress.')]))

    dialogue = [
        ('f', 'How did the first round go? I noticed Ben was standing near the door.'),
        ('m', 'He asked to sit out. I thought he was tired, but he said he hated it when everyone counted his mistakes.'),
        ('f', 'Did you ask what he would prefer?'),
        ('m', 'Yes. He wants to play with a partner. Lily has the opposite problem. She caught every pass and asked for a harder challenge.'),
        ('f', 'What if we split the group into two teams and race?'),
        ('m', 'I’m not sure. If we put the scores on the board, Ben might feel under pressure again.'),
        ('f', 'Good point. We could let each pair choose how far apart to stand. They can try to beat their own score.'),
        ('m', 'That might work. Do they have to tell us their scores?'),
        ('f', 'No, they can keep them private. But everyone has to change roles after a minute.'),
        ('m', 'Great. I’ll set up the cones. Could you explain why we’re changing the game?')]
    add('listen', 'Listening', 'The second round', '9 min',
        task([('Listen without the transcript. Which idea do the coaches reject, and why?', 'Сначала определите, от какой идеи отказались тренеры и почему.'),
              ('Listen again. Note one choice and one rule.', 'При повторном прослушивании найдите одно право выбора и одно правило.')])
        + listening('an2b1-club', dialogue, 'Between rounds', names={'f': 'Mia', 'm': 'Dan'})
        + deck('Read between the lines', [
            mc(ids('m'), 'What did Dan misunderstand?', ['Why Ben stopped playing', 'How long the round lasted', 'Who was leading the game']),
            mc(ids('m'), 'Why does Dan question the race?', ['They have no time.', 'Public scores could make Ben anxious.', 'Lily wants an easier activity.'], 1),
            mc(ids('m'), 'What can each pair decide?', ['When to change roles', 'Who explains the rules', 'How far apart to stand'], 2),
            mc(ids('m'), 'What will Mia probably do next?', ['Explain the new format', 'Write up the scores', 'Collect the cones'])])
        + lines(ids, ['Which line supports your last answer?']))

    add('grammar', 'Grammar', 'A rule, a choice or advice?', '10 min',
        reading('How much choice is there?', 'Compare the meaning before choosing the form.',
                ['You must change roles. Everyone has to change roles. Both express obligation.',
                 'You mustn’t share someone else’s score. It is forbidden.',
                 'You don’t have to share your own score. It is optional.',
                 'You should give specific feedback. That is advice. You could move closer. That is one possible solution.'])
        + rubric('a', 'Choose the form that matches the intention.', 'Различайте запрет и отсутствие обязанности.')
        + ex_select(ids, [
            ('Optional: You', 'don’t have to', ['mustn’t', 'don’t have to', 'have to'], 'announce your result.'),
            ('Forbidden: You', 'mustn’t', ['mustn’t', 'don’t have to', 'could'], 'laugh at a mistake.'),
            ('Club rule: Each player', 'has to', ['have to', 'has to', 'could'], 'change roles.'),
            ('Advice: You', 'should', ['mustn’t', 'should', 'have to'], 'praise effort as well as results.'),
            ('One possible solution: We', 'could', ['have to', 'mustn’t', 'could'], 'try a shorter distance.')])
        + rubric('b', 'Complete the second sentence using the word in brackets. Keep the meaning.')
        + ex_gaps(ids, [('It is optional for Lily to compete. Lily', ['doesn’t have to', "doesn\'t have to", 'does not have to'], 'compete.', 'have'),
                        ('Using a phone is forbidden. Players', ['mustn’t', "mustn\'t", 'must not'], 'use a phone.', 'must')], size=18)
        + lines(ids, ['Write two rules. Make one optional and one compulsory.']))

    add('sound', 'Pronunciation', 'Make the contrast clear', '4 min',
        listening('an2b1-echo', [('f', 'You don’t have to show your score.'), ('m', 'So I can show it if I want to?'),
                                ('f', 'Exactly. But you mustn’t show Ben’s score.'), ('m', 'Right. That’s his decision.')], 'What changes?')
        + rubric('a', 'Repeat the conversation. Stress DON’T HAVE TO, MUSTN’T and BEN’S. Then replace score with video.'))
    add('read', 'Reading', 'Did the change work?', '8 min',
        reading('Mia’s session notes', 'Find one sign of progress and one problem the new rules created.',
                ['In the first round, four of the twelve children sat out. Once we stopped announcing scores, eleven joined in. Ben completed six passes with a partner. Before the break, he had only managed two.',
                 'Lily moved further away from her partner after every successful pass. She loved the challenge, although her partner hardly caught the ball. When I asked who had chosen the distance, Lily looked surprised. “I thought it was my turn to decide,” she said.',
                 'Next time both players will have to agree before moving a cone. I’ll also ask each child privately how enjoyable the activity was. Counting passes tells me something, but it doesn’t tell me how everyone felt.'])
        + deck('Evidence or assumption?', [
            mc(ids('m'), 'How many more children joined in after the change?', ['Four', 'Three', 'One'], 1),
            mc(ids('m'), 'What was the weakness of the new format?', ['Nobody kept score.', 'It was too easy for everyone.', 'One player could control the difficulty.'], 2),
            mc(ids('m'), 'What is still unknown?', ['Whether everyone enjoyed the change', 'How many passes Ben completed', 'Who moved the cone'])])
        + lines(ids, ['Participation improved, but …', 'What would you ask Lily’s partner?']))
    add('talk', 'Speaking', 'Convince your assistant', '12 min',
        task([('You have twelve children, two balls and six cones. Plan a ten-minute session. Give children without a ball an active role.', 'Продумайте участие всех детей, включая тех, у кого нет мяча.'),
              ('Your assistant wants a public leaderboard. Disagree politely, explain a risk and suggest an alternative.', 'Обоснуйте возражение и предложите другой вариант.'),
              ('Halfway through, one ball goes missing. Adapt your plan and explain the changes to the children in 60 seconds.', 'В середине занятия остался один мяч. Измените план и объясните его группе.')])
        + reading('Useful language', 'Use at least three phrases, then try without prompts.',
                  ['I see your point, but what if …?', 'Instead of …, we could …', 'Everyone has to …, but you don’t have to …', 'If we do that, …'])
        + lines(ids, ['Minutes 1–5 …', 'Minutes 6–10 …', 'We’ll know the activity worked if …']))
    add('review', 'Reflection', 'Your coaching decision', '5 min',
        rubric('a', 'Return to your first answer. Has your opinion changed? Give two reasons and quote one detail from the session notes.')
        + selfcheck(ids, [('I can distinguish an optional action from a ban.', 'Различаю выбор и запрет.'),
                         ('I can support an opinion with evidence.', 'Могу обосновать мнение фактами.'),
                         ('I can negotiate a change of plan.', 'Могу обсудить изменение плана.')]))
    add('hw-prep', 'Homework', 'A message to the next coach', '15 min',
        reading('Write 100–120 words', 'Your colleague is taking over the group tomorrow.',
                ['Explain what went wrong and what improved. Include one figure from the notes. Recommend two changes and explain why they might help.',
                 'Use mustn’t, don’t have to, should and could. Link ideas with although and because. Finish with a question for your colleague.'])
        + lines(ids, ['What happened …', 'Evidence of progress …', 'Two changes and reasons …', 'My question …']) + send_box())
    case = dict(bad=[('She have to wait.', 'She has to wait.'), ('We should to adapt.', 'We should adapt.'),
                     ('He doesn’t has to play.', 'He doesn’t have to play.')],
                ok=['They could take turns.', 'You mustn’t leave anyone out.', 'She has to adjust the task.', 'We should ask first.'])
    add('games', 'Games', 'Play and review', 'Bonus', games_block(lid, [(c[0], c[2]) for c in cards], case))
    data, html = lesson(meta, {}, secs, '1B · At the club', 'Adapt a game for different abilities and explain your decisions.',
                        ['B1', 'Coaching', '60 min'])
    return [(data, html, vocab_of(cards))]
