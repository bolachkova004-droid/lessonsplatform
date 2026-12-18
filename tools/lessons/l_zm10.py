"""5B · The Psychology of Manipulation."""
from kit import (Ids, bank, deck, ex_select, games_block, lesson, lines, mc,
                 reading, section, send_box, vocab_of, easy, ex_gaps, ex_lines, ex_order,
                 listening, rubric, say_list, talk)


def build():
    owner = 'zakhar-mikhail'
    lid = owner + '-10'
    ids = Ids('zm10')
    grammar = 'make / let + object + bare infinitive · get / persuade + object + to-infinitive · be made to'
    meta = dict(id=lid, owner=owner, code='5B', title='The Psychology of Manipulation',
                level='B1+ → B2', category='Psychology', minutes='90 min', grammar=grammar,
                date='2026-12-28', privateLive=True, draft=False, hwSection='zm10-hw-prep',
                gvp=dict(g=grammar, v='pressure tactics and informed choices', p='stress in persuade and recommend'))
    secs = []

    def add(key, label, title, minutes, body):
        sid = 'zm10-' + key
        secs.append((sid, label, section(sid, label, title, minutes, body)))

    add('start', 'Lead-in', 'The 90-second decision', '5 min',
        reading('Buy or pass?', 'Decide before you compare answers.', ["You have £20. A pass to an online film festival costs £18. The screen says “Offer ends in 90 seconds. 94% of viewers recommend it.” Would you buy it? Decide separately. Which word or number influenced you most? What would you check first?"])
        + lines(ids, ['My decision and the reason…']))
    add('read', 'Reading', 'The screenshot', '8 min',
        reading('Two friends, one offer', "Read to find out why two friends made different decisions. Which details can you verify?", ["At 7:58, Leo sent Max a screenshot of the festival page. “Quick! We can watch the final together and vote for the winner.” Max opened the link. A red clock was counting down. Below it, a row of gold stars flashed above the words “94% recommend it”. Max bought a pass with six seconds left.","Leo was about to pay when his phone died. By the time he found a charger, five minutes had passed. He opened the page again. The same £18 pass was still there, and the clock was back at 90 seconds. He tried once more. Same result.","This time Leo tapped the little star next to the percentage. Seventeen out of eighteen people had recommended last year’s opening film. Nobody had asked them about this year’s festival. Then he noticed something else. Anyone could stream the final for free. Only pass holders could vote.","“I got you into the preview last week,” Max wrote. “You owe me one. Just buy it.” Leo typed “Fine”, then deleted it. He wanted to watch the film with Max. He didn’t particularly want to vote.","A minute later, Max sent another message. “Sorry. I still want my vote. Bring popcorn?”"])
        + deck('Check the evidence', [
            mc(ids('m'), "Which discovery most directly challenges the claim that the £18 offer is about to end?", ["The final can be watched without a pass.","The same price appears with a fresh countdown after the deadline.","The rating refers to a film from last year."], 1),
            mc(ids('m'), 'Who gave the rating?', ['Viewers of last year’s opening film', 'All pass holders', 'This year’s voters']),
            mc(ids('m'), 'What does the pass add?', ['Free popcorn', 'The right to vote', 'A longer film'], 1)])
        + reading('Pair check', 'Fact or assumption?', ["PAIR CHECK  •  A: Retell the story from Max’s point of view. B: Interrupt twice to separate a fact from an assumption. Swap. Why might £18 still be worth it for Max?"])
        + talk('v', ['Which discovery would make you ask for a refund? Why?', 'What could Max have written instead of “You owe me one”?', 'Who is more responsible for the rushed purchase, Max or the designer? Explain your split in percentages.']))
    cards = [
        ('social proof', 'Using other people’s choices as evidence', 'социальное доказательство', 'Five stars can act as social proof.', '⭐'),
        ('reciprocity', 'Returning a favour', 'взаимность', 'Max appealed to reciprocity.', '🤝'),
        ('artificial urgency', 'Pressure from a false deadline', 'искусственная срочность', 'The clock created artificial urgency.', '⏰'),
        ('misleading', 'Giving the wrong impression', 'вводящий в заблуждение', 'The rating was misleading.', '🔎'),
        ('deadline', 'The last moment to act', 'крайний срок', 'When is the deadline?', '📅'),
        ('owe', 'Have a duty to give something back', 'быть должным', 'I owe you a favour.', '🎁'),
        ('persuade', 'Convince someone to act', 'убедить', 'Did you persuade him to wait?', '💬'),
        ('claim', 'A statement that needs evidence', 'утверждение', 'Check the claim before you pay.', '📢')]
    terms = [c[0] for c in cards[:3]]
    add('vocab', 'Vocabulary', 'Name the pressure', '8 min',
        bank('5B', 'Pressure tactics', cards)
        + ex_select(ids, [(clue, terms[i], terms, '') for clue, i in [
            ('A favour becomes a debt.', 1), ('The countdown keeps restarting.', 2), ('A high rating attracts buyers.', 0)]])
        + reading('Discuss', 'Quote the evidence. Rewrite one line fairly.', ["Challenge: Is the percentage false, misleading or both? Explain the difference."])
        + talk('v', ['What kind of social proof works on you?', 'How could a deadline protect customers?', 'When does reciprocity become pressure? Give two versions of the same request.']))

    x = Ids('zm10-plus')

    def key(title, answers):
        return ('<details><summary>' + title + '</summary>'
                + reading('Compare and explain', 'What changed?', answers) + '</details>')

    def check(title, rows):
        return deck(title, [mc(x('quiz'), q, list(opts)) for q, *opts in rows])

    add('listen', 'Listening', 'The meeting nobody filmed', '9 min',
        rubric('a', 'Listen without the transcript. Who changes their mind, and what stays on the page?')
        + listening('zm10-studio', [
            ('f', 'Yesterday we sold ninety passes. That’s twice as many as on Monday. Your countdown worked, Ben.'),
            ('m', 'Maybe. A famous director also shared our link yesterday. Did you get the team to check where the buyers came from?'),
            ('f', 'I tried. Our report only shows clicks. Sixty people clicked on her link, but I can’t tell you how many paid.'),
            ('m', 'And I got a message from a viewer. He says the timer made him buy a pass just to watch the final.'),
            ('f', 'But we let everyone watch for free. It says so right below the payment button.'),
            ('m', 'On a laptop, yes. On my phone I have to scroll twice to see it. Let me show you.'),
            ('f', 'Oh. I thought it was on the first screen. All right, you’ve persuaded me to move it above the button.'),
            ('m', 'And the clock? Could we replace it with the actual voting deadline?'),
            ('f', 'Voting closes at eight on Friday. Keep a clock, but make it count down to that. No more resets.'),
            ('m', 'Deal. Next week, let’s test two layouts with the same audience and the same price.')
        ], 'Inside the festival office', names={'f': 'Nina', 'm': 'Ben'})
        + check('Listen again for the evidence', [
            ('How many passes did they sell on Monday?', '45', '60', '90'),
            ('What else could explain the rise?', 'A director shared the link.', 'The price fell.', 'Voting opened early.'),
            ('What does sixty refer to?', 'People who clicked', 'Confirmed buyers', 'Refunds'),
            ('Why does Nina change her mind?', 'She sees the mobile layout.', 'The director complains.', 'Ben shows her sales figures.'),
            ('What will the new timer show?', 'Time left to vote', 'Time left to watch for free', 'Time until the price rises')])
        + rubric('b', 'A quotes a number. B explains what it cannot prove. Swap. Then replay Nina’s change of mind and copy her intonation.')
        + talk('v', ['If you were Ben, what would you measure next?', 'Would you refund the viewer who missed the free option? Why?', 'What could Nina do to test her claim about the timer?']))

    rule = easy('Who influenced whom?',
        'Сначала найдите двух участников. В <b>The timer made Max rush</b> таймер влияет на Макса, а торопится Макс. Поэтому после made стоит <b>Max</b>, затем действие <b>rush</b>. Выбор формы зависит от первого глагола.',
        [[('make / let', 'a'), ('me / him / us', 'b'), ('wait', 'c')],
         [('get / persuade', 'a'), ('her / them', 'b'), ('to wait', 'd')],
         [('We', 'b'), ('were made', 'a'), ('to wait', 'd')],
         [('We', 'b'), ('were allowed', 'a'), ('to leave', 'd')]],
        [('⏰', 'The countdown made me panic.'), ('🎬', 'They let us watch the final.'),
         ('📱', 'I got Ben to check the app.'), ('💬', 'Ben persuaded Nina to change the page.'),
         ('🔒', 'We were made to sign in.'), ('🎟️', 'We were allowed to vote.')],
        [('It made me to click.', 'It made me click.', 'После make в активном залоге глагол идёт без to.'),
         ('She let we vote.', 'She let us vote.', 'После let нужна объектная форма местоимения.'),
         ('I got him check.', 'I got him to check.', 'После get + человек нужно to.'),
         ('We were made wait.', 'We were made to wait.', 'В пассиве у make появляется to.'),
         ('We were let to vote.', 'We were allowed to vote.', 'Для разрешения в пассиве обычно используют be allowed to.')],
        note='Время отмечаем на первом глаголе. She makes me wait → She made me wait → Did she make you wait? У let прошедшая форма тоже let. В пассиве меняется be — am made, was made, were made.',
        choose=[('Что-то вызвало реакцию или кого-то заставили?', '<b>make</b> · The advert made me laugh. Намерение необязательно.'),
                ('Кто-то дал разрешение?', '<b>let</b> · They let me in. С действием — They let me enter.'),
                ('Удалось добиться действия, способ не важен?', '<b>get</b> · I got him to reply. Возможно, хватило напоминания.'),
                ('Человека убедили доводами?', '<b>persuade</b> · I persuaded him to stay. Слово подчёркивает убеждение.'),
                ('Начинаем с того, кого заставили или кому разрешили?', '<b>be made to</b> или <b>be allowed to</b>. They made me pay → I was made to pay.')])

    add('grammar', 'Grammar', 'Who made you do it?', '12 min',
        reading('Notice the patterns', 'Which sentence wrongly claims Leo changed Max’s mind?', ["Notice the patterns: The clock made Max rush. The site let Leo watch for free. Max tried to get Leo to pay. Leo persuaded Max to wait. In the passive: Max was made to rush."])
        + rule
        + reading('The same action, four stories', 'Why did Max stay?', [
            'They made Max stay. → He had no choice. They let Max stay. → He had permission, but we do not know whether he stayed.',
            'They got Max to stay. → He stayed, but how did they manage it? They persuaded Max to stay. → They talked him into it.',
            'I tried to persuade Jo to join. → We know I tried. I persuaded Jo to join. → I convinced Jo. Which version leaves the outcome open?'])
        + rubric('a', 'Choose the form, then name the person doing the second action.')
        + ex_select(ids, [
            ('The stars made the offer', 'look', ['look', 'to look'], 'reliable.'),
            ('The link lets us', 'watch', ['watch', 'watching'], 'the final.'),
            ('Could you get them', 'to explain', ['explain', 'to explain'], 'the rating?'),
            ('Nobody persuaded Leo', 'to buy', ['buy', 'to buy'], 'a pass.'),
            ('We were made', 'to wait', ['wait', 'to wait'], 'outside.')])
        + lines(ids, ['Correct the invented example. Max tried to persuade…'])
        + key('Check the story', ['Leo never persuaded Max to wait. Max tried to persuade Leo to buy a pass, but Leo wanted to watch for free.']))
    add('practice', 'Practice', 'From form to meaning', '14 min',
        rubric('a', 'Choose the reading that best matches the evidence. Explain why the other version goes too far.')
        + check('What do we actually know?', [
            ('“The clip made me laugh.” Was that necessarily the editor’s aim?', 'No. It describes an effect.', 'Yes. Make always means deliberate force.'),
            ('“They let us vote.” Did we vote?', 'We had permission. Our choice is unknown.', 'Yes, everyone voted.'),
            ('“I tried to persuade him to pay.” What is certain?', 'There was an attempt.', 'He agreed to pay.'),
            ('“I got Nina to move the text.” What does this tell us?', 'She moved it. The method is unclear.', 'She had no choice.'),
            ('Nina agreed after seeing the evidence. Which verb highlights the argument?', 'persuaded', 'let', 'forced')])
        + rubric('b', 'Type the missing form. Include to only where necessary.')
        + ex_gaps(x, [
            ('The pop-up made me', 'stop', 'scrolling.', 'stop'),
            ('Nina let us', 'see', 'the figures.', 'see'),
            ('Ben got the team', 'to test', 'the page.', 'test'),
            ('Who persuaded you', 'to stay', 'until the end?', 'stay'),
            ('We were made', 'to enter', 'a code.', 'enter'),
            ('Were they allowed', 'to leave', 'early?', 'leave'),
            ('Did the timer', 'make', 'you nervous?', 'make'),
            ('She never lets', 'him', 'use her account.', 'he')])
        + rubric('c', 'Rebuild each sentence. Then say it again with a different subject.')
        + ex_order(x, [
            (['check', 'The message', 'my balance', 'made', 'me'], 'The message made me check my balance'),
            (['to reply?', 'you', 'How did', 'get', 'them'], 'How did you get them to reply?'),
            (['to wait', 'We', 'outside', 'were made'], 'We were made to wait outside'),
            (['let', 'vote twice', 'The app', 'us', 'did not'], 'The app did not let us vote twice')])
        + rubric('d', 'Rewrite in the passive. Keep the tense and omit the agent. Use full forms.')
        + ex_lines(x, [
            ('They made us register. → We …', 'We were made to register.'),
            ('They let Mia enter. → Mia …', 'Mia was allowed to enter.'),
            ('They make voters show ID. → Voters …', 'Voters are made to show ID.'),
            ('They did not let me vote. → I …', 'I was not allowed to vote.')], 'Write the whole sentence…')
        + talk('g', ['What has an app made you do by accident?', 'How could you get a friend to watch a film they usually avoid?', 'What should free users be allowed to do?']))

    add('sound', 'Pronunciation', 'One line, three suspects', '4 min',
        rubric('a', 'Listen for the weak sound /tə/ in to. Clap on the stressed syllable of persuade and recommend.')
        + say_list([('persuade', 'perSUADE'), ('recommend', 'recomMEND'),
                    ('She persuaded me to wait.', 'She persuaded me tə WAIT.'),
                    ('They made me wait.', 'They MADE me WAIT.'),
                    ('I was made to wait.', 'I was MADE tə WAIT.')])
        + reading('Correct your partner', 'A reads a false claim. B stresses just the correction. Then swap.',
            ['Nina persuaded Max to wait. → BEN persuaded Max to wait.',
             'Ben persuaded Leo to wait. → Ben persuaded MAX to wait.',
             'Ben persuaded Max to pay. → Ben persuaded Max to WAIT.']))

    add('auction', 'Auction', 'Buy the clean lines', 'Bonus · 8 min',
        reading('£10 each · sealed bids', 'You are buying accurate English. Four lines contain errors.',
            ['Write down your bids separately. Spend up to £10 in whole pounds. Reveal together. The higher bidder buys the line. On a tie, both buy it.',
             'A correct line earns your stake as profit. An error costs your stake. The other player can earn £1 for a repair. On a tie, both can repair independently.',
             '1   The preview made me want a pass.', '2   They let us to see the trailer.',
             '3   We were made pay twice.', '4   She got me to check the small print.',
             '5   He persuaded I to stay.', '6   Did they let you vote?',
             '7   I was allowed to leave early.', '8   The stars made the offer to look safer.'])
        + lines(x, ['My bids for 1–8…', 'My repairs…', 'Profit minus losses…'])
        + key('Open after both players bid', [
            'Buy 1, 4, 6 and 7. In 1, make controls want. Want then takes a noun.',
            '2   They let us see the trailer. No to after let + us.',
            '3   We were made to pay twice. Passive make needs to.',
            '5   He persuaded me to stay. Use the object pronoun.',
            '8   The stars made the offer look safer. Active make takes the bare infinitive.']))

    add('detectives', 'Pair work', 'Pressure detectives', '6 min',
        reading('Twenty seconds per clue', 'Alternate A and B.', ["Take turns as reader and detective. The detective has 20 seconds to name the tactic and ask a useful question. One point for each. A real deadline can be fair. Give a reason before you decide.","A1   “Nine out of ten creators use this app.”","B1   “I covered your shift. You can’t say no now.”","A2   “Registration closes at noon because the bus leaves at 12:15.”","B2   “Last chance!” The same email arrives every morning.","Tie-break: Rewrite one line so the listener can freely say no."]))
    add('speak', 'Speaking', 'Two voice notes', '6 min',
        reading('Find a compromise', 'Change roles after round one.', ["Partner A, you’re Max. You care about voting and want company. Partner B, you’re Leo. You want to spend at most £5. Record or perform a 30-second message each. Agree on a plan. Then swap roles. This time the final is free only at the library, which closes halfway through the film. Find a new solution.","Try: “I see why that matters to you, but…” / “What exactly does that figure refer to?” / “I’d rather… How about…?”"])
        + lines(ids, ['Our final plan…']))
    add('discussion', 'Discussion', 'Where would you draw the line?', '12 min',
        reading('Three rounds · four minutes each', 'Pick one question from each set. Keep the others for a rematch.',
            ['First, give your own answer and a real or invented example. Your partner must summarise your view before disagreeing. Swap who starts each round.',
             'Round 1 · Ask “Would your answer change if nobody knew?”',
             'Round 2 · Change one detail of the situation. Find the point where your partner changes their mind.',
             'Round 3 · Defend the opposite view for 30 seconds. End with a rule you can both accept.'])
        + reading('01   Friends and favours', 'Use owe, let or persuade.', [
            '1. A friend buys two tickets without asking you. What, if anything, do you owe them?',
            '2. When did someone persuade you to try something you ended up loving? Why did you trust them?',
            '3. Your group has voted for a trip you cannot afford. Who should bring up the price, and how?',
            '4. A friend says “If you trusted me, you wouldn’t ask.” How could you reply without starting a fight?',
            '5. Is it fair to remind a friend of an old favour? Give one example on each side.',
            '6. Would you let a friend read your private messages to prove you were telling the truth? What else could you offer?'])
        + reading('02   Tech and attention', 'Use make, get or be allowed to.', [
            '7. A streak makes you practise every day. At what point does it start controlling you?',
            '8. You can turn off only one feature — autoplay, read receipts or public likes. Which goes first and who loses out?',
            '9. An AI assistant recommends a paid upgrade. What would you ask before following its advice?',
            '10. Should an app be allowed to show your friends that you are online by default? Who benefits?',
            '11. How would you get people to open a language app without sending notifications?',
            '12. Two creators review the same phone. One was paid, the other got it free. What would make either review credible?'])
        + reading('03   Money and grey areas', 'Use misleading, social proof or be made to.', [
            '13. A shop shows a real countdown, but runs the same sale tomorrow. What should the advert say?',
            '14. Would you trust 18 detailed reviews or 2,000 star ratings? What could reverse your choice?',
            '15. A charity uses guilt to raise twice as much money. Does the result justify the method?',
            '16. Should people be made to wait a day before an expensive online purchase? Who sets the price limit?',
            '17. A free trial takes one click to start and a phone call to cancel. What would a fair system look like?',
            '18. You earn a bonus for each festival pass sold. What would you refuse to say to a customer, even if it were technically true?'])
        + reading('Keep it going', 'Try a different follow-up each time.', [
            'If I understand you correctly, you’re saying … Is that fair?',
            'What makes that different from …? • Can you think of a counterexample?',
            'Who pays the price for that choice? • What evidence would change your mind?'])
        + lines(x, ['Our biggest disagreement…', 'One point my partner persuaded me to reconsider…', 'Our shared rule…']))

    add('debate', 'Debate', 'The verdict', '6 min',
        reading('The honest festival page', 'Defend both sides.', ["Debate: Should websites be allowed to show a countdown if the price stays the same afterwards? A argues for regulation. B defends the website. Prepare for one minute. Give an example, challenge one assumption and switch sides. Agree on one rule for an honest festival page.","Exit ticket: Finish “I almost let …” and “Next time I’ll check …”."])
        + rubric('b', 'Write a two-line festival advert. Give the real voting deadline and say what is free. Trade screens and remove one misleading word.')
        + lines(x, ['Headline…', 'What is free and what costs £18…'])
        + lines(ids, ['Our rule…', 'I almost let…', 'Next time I’ll check…']))
    add('hw-prep', 'Homework', 'Before you click Buy', '120–150 words',
        reading('School blog', 'Individual writing', ["Write 120–150 words for a school blog: “Before you click Buy”. Invent a short advert, identify two pressure tactics and explain what information is missing. Rewrite the advert fairly. Use make or let + verb and get or persuade + object + to + verb. Underline both patterns. End with one question readers should ask themselves. Bring your advert to the next lesson for your partner to analyse."])
        + reading('Before you send', 'Check the verbs and the evidence.', [
            'Active · made me rush / let me leave. Passive · was made to wait / was allowed to leave. Persuasion · got me to check / persuaded me to stay.',
            'Did you quote the advert, name two tactics and explain who benefits? Does the reader still have a real choice?'])
        + lines(ids, ['Original advert…', 'Two tactics and missing facts…', 'Fair version…', 'Question for readers…']) + send_box())
    case = dict(bad=[('It made me to rush.', 'It made me rush.'), ('Let me to check.', 'Let me check.'),
                     ('I got him wait.', 'I got him to wait.')],
                ok=['They let me vote.', 'I was made to wait.', 'He persuaded me to check.', 'It made me think.'])
    add('games', 'Games', 'Play and review', 'Bonus', games_block(lid, [(c[0], c[2]) for c in cards], case))
    data, html = lesson(meta, {}, secs, '5B · Psychology', 'Spot pressure, question a claim and say no politely.',
                        ['B2', 'Pair work', '90 min'])
    return [(data, html, vocab_of(cards))]
