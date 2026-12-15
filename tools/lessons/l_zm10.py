"""5B · The Psychology of Manipulation."""
from kit import (Ids, bank, deck, ex_select, games_block, lesson, lines, mc,
                 reading, section, send_box, vocab_of)


def build():
    owner = 'zakhar-mikhail'
    lid = owner + '-10'
    ids = Ids('zm10')
    grammar = 'make / let + object + bare infinitive · get / persuade + object + to-infinitive · be made to'
    meta = dict(id=lid, owner=owner, code='5B', title='The Psychology of Manipulation',
                level='B1+ → B2', category='Psychology', minutes='60 min', grammar=grammar,
                date='2026-12-28', privateLive=True, draft=False, hwSection='zm10-hw-prep',
                gvp=dict(g=grammar, v='pressure tactics and informed choices', p='stress in persuade and recommend'))
    secs = []

    def add(key, label, title, minutes, body):
        sid = 'zm10-' + key
        secs.append((sid, label, section(sid, label, title, minutes, body)))

    add('start', 'Lead-in', 'The 90-second decision', '5 min',
        reading('Buy or pass?', 'Decide before you compare answers.', ["You have £20. A pass to an online film festival costs £18. The screen says “Offer ends in 90 seconds. 94% of viewers recommend it.” Would you buy it? Decide separately. Which word or number influenced you most? What would you check first?"])
        + lines(ids, ['My decision and the reason…']))
    add('read', 'Reading', 'The screenshot', '10 min',
        reading('Two friends, one offer', "Read to find out why two friends made different decisions. Which details can you verify?", ["At 7:58, Leo sent Max a screenshot of the festival page. “Quick! We can watch the final together and vote for the winner.” Max opened the link. A red clock was counting down. Below it, a row of gold stars flashed above the words “94% recommend it”. Max bought a pass with six seconds left.","Leo was about to pay when his phone died. By the time he found a charger, five minutes had passed. He opened the page again. The same £18 pass was still there, and the clock was back at 90 seconds. He tried once more. Same result.","This time Leo tapped the little star next to the percentage. Seventeen out of eighteen people had recommended last year’s opening film. Nobody had asked them about this year’s festival. Then he noticed something else. Anyone could stream the final for free. Only pass holders could vote.","“I got you into the preview last week,” Max wrote. “You owe me one. Just buy it.” Leo typed “Fine”, then deleted it. He wanted to watch the film with Max. He didn’t particularly want to vote.","A minute later, Max sent another message. “Sorry. I still want my vote. Bring popcorn?”"])
        + deck('Check the evidence', [
            mc(ids('m'), "Which discovery most directly challenges the claim that the £18 offer is about to end?", ["The final can be watched without a pass.","The same price appears with a fresh countdown after the deadline.","The rating refers to a film from last year."], 1),
            mc(ids('m'), 'Who gave the rating?', ['Viewers of last year’s opening film', 'All pass holders', 'This year’s voters']),
            mc(ids('m'), 'What does the pass add?', ['Free popcorn', 'The right to vote', 'A longer film'], 1)])
        + reading('Pair check', 'Fact or assumption?', ["PAIR CHECK  •  A: Retell the story from Max’s point of view. B: Interrupt twice to separate a fact from an assumption. Swap. Why might £18 still be worth it for Max?"]))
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
        + reading('Discuss', 'Quote the evidence. Rewrite one line fairly.', ["Challenge: Is the percentage false, misleading or both? Explain the difference."]))
    add('grammar', 'Grammar', 'Who made you do it?', '10 min',
        reading('Notice the patterns', 'One example invents an event. Find it.', ["Notice the patterns: The clock made Max rush. The site let Leo watch for free. Max tried to get Leo to pay. Leo persuaded Max to wait. In the passive: Max was made to rush."])
        + ex_select(ids, [
            ('The stars made the offer', 'look', ['look', 'to look'], 'reliable.'),
            ('The link lets us', 'watch', ['watch', 'watching'], 'the final.'),
            ('Could you get them', 'to explain', ['explain', 'to explain'], 'the rating?'),
            ('Nobody persuaded Leo', 'to buy', ['buy', 'to buy'], 'a pass.'),
            ('We were made', 'to wait', ['wait', 'to wait'], 'outside.')])
        + lines(ids, ['Correct the invented example. Max tried to persuade…']))
    add('detectives', 'Pair work', 'Pressure detectives', '8 min',
        reading('Twenty seconds per clue', 'Alternate A and B.', ["Take turns as reader and detective. The detective has 20 seconds to name the tactic and ask a useful question. One point for each. A real deadline can be fair. Give a reason before you decide.","A1   “Nine out of ten creators use this app.”","B1   “I covered your shift. You can’t say no now.”","A2   “Registration closes at noon because the bus leaves at 12:15.”","B2   “Last chance!” The same email arrives every morning.","Tie-break: Rewrite one line so the listener can freely say no."]))
    add('speak', 'Speaking', 'Two voice notes', '8 min',
        reading('Find a compromise', 'Change roles after round one.', ["Partner A, you’re Max. You care about voting and want company. Partner B, you’re Leo. You want to spend at most £5. Record or perform a 30-second message each. Agree on a plan. Then swap roles. This time the final is free only at the library, which closes halfway through the film. Find a new solution.","Try: “I see why that matters to you, but…” / “What exactly does that figure refer to?” / “I’d rather… How about…?”"])
        + lines(ids, ['Our final plan…']))
    add('debate', 'Debate', 'The verdict', '11 min',
        reading('The honest festival page', 'Defend both sides.', ["Debate: Should websites be allowed to show a countdown if the price stays the same afterwards? A argues for regulation. B defends the website. Prepare for one minute. Give an example, challenge one assumption and switch sides. Agree on one rule for an honest festival page.","Exit ticket: Finish “I almost let …” and “Next time I’ll check …”."])
        + lines(ids, ['Our rule…', 'I almost let…', 'Next time I’ll check…']))
    add('hw-prep', 'Homework', 'Before you click Buy', '120–150 words',
        reading('School blog', 'Individual writing', ["Write 120–150 words for a school blog: “Before you click Buy”. Invent a short advert, identify two pressure tactics and explain what information is missing. Rewrite the advert fairly. Use make or let + verb and get or persuade + object + to + verb. Underline both patterns. End with one question readers should ask themselves. Bring your advert to the next lesson for your partner to analyse."])
        + lines(ids, ['Original advert…', 'Two tactics and missing facts…', 'Fair version…', 'Question for readers…']) + send_box())
    case = dict(bad=[('It made me to rush.', 'It made me rush.'), ('Let me to check.', 'Let me check.'),
                     ('I got him wait.', 'I got him to wait.')],
                ok=['They let me vote.', 'I was made to wait.', 'He persuaded me to check.', 'It made me think.'])
    add('games', 'Games', 'Play and review', 'Bonus', games_block(lid, [(c[0], c[2]) for c in cards], case))
    data, html = lesson(meta, {}, secs, '5B · Psychology', 'Spot pressure, question a claim and say no politely.',
                        ['B2', 'Pair work', '60 min'])
    return [(data, html, vocab_of(cards))]
