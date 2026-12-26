"""Вторая часть аудирования для уроков B1–B2: вместе с первой частью получается 2–3 минуты звучания.
Реплики чередуются: первый и второй собеседник из первой части. Подключается из kit.lesson()."""

PARTS = {}


def _part(lid, names, script, quiz):
    PARTS[lid] = (names, [t.strip() for t in script.strip().split('\n')], [row.split('~') for row in quiz.strip().split('\n')])


_part('iola-next-5a', ('Ruby', 'Jack'), """
So, you got the camera and the tripod in the end. How did the first weekend go?
Honestly, not very well. I stayed in the garden, like you said, but the sunset was behind the sports hall. I could only see half the sky.
That's a shame. Did you try to film from the gate instead?
I wanted to, but you told me I mustn't take the camera outside the school. The gate is technically outside, isn't it?
Technically, yes. You could have asked Mrs Green. Teachers can give permission for one evening.
I didn't know that. Is it written anywhere?
It's on the second page of the form, which nobody reads. I should probably move it to the first page.
You should. There's something else. When I gave the tripod back, one of the legs was loose.
Was it loose when you borrowed it?
I think so, but I can't prove it. I didn't take a photo, because it's optional.
It is optional, but it protects you. From next week I'm going to suggest that everyone takes one.
Would people actually do it? It takes time, and most of us are in a hurry after lessons.
It takes ten seconds. Arguing about a broken leg takes much longer.
Fair enough. Do I have to pay for the repair?
No, you don't. It's an old tripod, and the screw just needs to be tightened. But you have to write it in the list, so the next person knows.
All right. Can I book it again for Friday, or has someone else reserved it?
Friday is free until five. After that the drama club needs it, so you mustn't be late.
""", """What was the problem with the sunset?~The sports hall was in the way~It was raining~The camera had no battery
Who can give permission to film outside school?~A teacher~Ruby~The drama club
What does Ruby plan to suggest?~Everyone should take a photo~Everyone should pay a deposit~Nobody should use the tripod
Does Jack have to pay for the repair?~No, he doesn't~Yes, half of it~Yes, all of it""")

_part('iola-next-5b', ('Mia', 'Leo'), """
It's been a week. Are you still thinking about that Wednesday class?
I am. I've even written a plan. If eight people came, we would have four bikes and work in pairs.
That sounds sensible. Where would you get four bikes?
If people brought their own, it wouldn't be a problem. But what if someone didn't have one?
We could ask the school to lend us two. They have a shed full of old ones.
If they were old, they would be perfect. Nobody would worry about breaking them.
What would you teach in the first lesson?
How to fix a flat tyre. If you can do that, you can get home from almost anywhere.
And the second?
Brakes, maybe. But I'm not sure. If a beginner adjusted them badly, someone could get hurt.
Then you could check every bike at the end. Would that make you feel better?
A bit. I would feel much better if there were two of us.
My neighbour used to work in a bike shop. If I asked him nicely, he might help.
Would he want to be paid? There's no fee in the swap.
He wouldn't get money, but he could join your class or mine. He's been talking about learning to cook.
Your class? What are you going to teach?
Bread. If everything goes well, we'll eat it while you're still washing the oil off your hands.
""", """How many bikes would Leo need for eight people?~Four~Eight~Two
What would he teach first?~Fixing a flat tyre~Adjusting brakes~Painting a frame
Why is he unsure about brakes?~Someone could get hurt~The tools are expensive~Nobody has brakes
What is Mia going to teach?~Bread making~Cooking soup~Bike repair""")

_part('milana-next-4b', ('Vera', 'Tim'), """
You asked about the courtyard yesterday, and I found something. Look, this is your grandfather.
Is that him on the bench? He looks so young. What's he doing?
He used to play chess there with the man from number three. They would argue about every move.
Did they use to play for money?
No, for bread. The loser had to go to the shop early the next morning and stand in the queue.
How long did the queue use to be?
On Saturdays it would go round the corner. You met everyone there, whether you wanted to or not.
Was it boring?
Sometimes. But that's where we used to hear the news. Who was getting married, who had a new baby, whose son had left.
Now people read all that on their phones.
They do, and it's faster. I'm not sure it's kinder.
What did you use to do when you were my age? Apart from queuing.
I used to make dresses for the girls next door. My mother had an old sewing machine, and I would work at it until she switched the light off.
I didn't know you could sew. Can you still do it?
My eyes aren't what they used to be. But I could show you, if you've got the patience.
Would you start with something easy? A bag, maybe?
A bag it is. Bring some strong material on Sunday, and leave that telephone in your pocket.
""", """What did Tim's grandfather use to do on the bench?~Play chess~Read the paper~Sell bread
What did the loser have to do?~Queue at the shop~Pay money~Wash the dishes
What did Vera use to make?~Dresses~Bags~Cakes
What should Tim bring on Sunday?~Strong material~Bread~An old photo""")

_part('marina-next-4b', ('Nina', 'Oleg'), """
Right, we've asked around and it isn't Mrs Petrova. So what have we got?
A jar of jam, a card about a cat and a newspaper from last week. The cat must be important.
It might be the grey one that sits by the bins.
That can't be it. The grey one lives with the caretaker. He feeds it twice a day.
Then there must have been another cat. Didn't the landlord say the last family kept one?
He said they weren't allowed pets. But they could have been feeding someone else's.
Look at the writing on the card. The letters are very shaky.
So the person might be quite old. Or they might have written it on their knee.
And look, there's a tiny stamp on the bottom of the jar. It says it was made at the summer market.
Anyone could buy it there.
No, this is the label people use when they make it themselves. You pay for a table and they give you the stickers.
In that case the sender must have had a table. The market office might have a list.
They can't give us other people's names, Oleg.
They could pass on a message, though. We could explain that the family has moved.
Do we know where they moved to?
The landlord might. He must have sent them their deposit.
Good. I'll write to the market, and you ring the landlord. And nobody opens that jam yet.
""", """Why can't it be the grey cat?~It lives with the caretaker~It doesn't like people~It ran away
What do the shaky letters suggest?~The writer might be old~The writer is a child~The card is very old
Where was the jam made?~It was sold at the summer market~It came from a supermarket~Nina made it
What will Oleg do?~Ring the landlord~Write to the market~Open the jam""")

_part('yulia-k-next-3b', ('Lena', 'Max'), """
I've had an answer from the school. You'll never guess who replied.
Katya? Did she remember to send the list after all?
No, it was the old caretaker. He says he remembers moving a metal box when they built the new gym.
Did he say where he put it?
He tried to remember, but it was a long time ago. He suggested looking in the attic above the library.
I hate that attic. I remember going up there for a school play and getting completely covered in dust.
You also stopped to try on every costume, so we missed the rehearsal.
I don't remember doing that at all.
I have a photo. Anyway, the head teacher says we can go on Friday, if we promise to leave everything as we find it.
I'll have to stop working early. I'll try to swap my shift.
Don't forget to ask today. Last time you meant to ask, and you remembered on the morning.
Fine, I'll send a message now. What will you do if we find it?
I want to read my letter first, on my own. I've tried imagining what I wrote, and I can't.
I regret writing mine. I think I promised to be a pilot.
You're scared of flying.
Exactly. Maybe we should stop to think before we open them.
No. We've waited long enough. And remember to bring a torch, because the light up there doesn't work.
""", """Who replied to the message?~The old caretaker~Katya~The head teacher
What does Max remember about the attic?~Getting covered in dust~Missing a rehearsal~Finding a costume
What must Max do before Friday?~Try to swap his shift~Buy a torch~Call Katya
What does Max think he promised?~To become a pilot~To write a book~To move abroad""")

_part('ksenia-next-5a', ('Nora', 'Dan'), """
I rang the caretaker again. You won't like this.
What did he say?
He said he had unlocked Studio Two at half past seven, and the room was empty. Then I asked him whether any window was open.
And was it?
He said he hadn't checked, because he was in a hurry to go home.
Did you ask him what the knocks had sounded like?
I did. He said they had been slow and heavy, not like the drummer's box at all.
So something made a noise at seven twenty. Who was in the building?
I asked the woman at reception that. She told me that only our team had signed in, but she wasn't sure that everyone had signed out the day before.
You're not saying someone slept here.
I'm saying I asked her if it was possible, and she didn't say no.
What about the original caller? Did she leave a number?
She did. When I phoned, she asked me who I was and why I was calling so late.
Did she remember anything new?
She wanted to know if we had a lift. She said that before the knocking she had heard a sound like metal doors.
We don't have a lift.
That's what I told her. Then she asked which station she had been listening to.
""", """What had the caretaker not checked?~The window~The door~The lift
How did the knocks sound?~Slow and heavy~Fast and light~Like music
Who had signed in, according to reception?~Only the team~A visitor~The caller
What did the caller ask about?~A lift~A drum~A radio""")

_part('zakhar-mikhail-next-5d', ('Jo', 'Dan'), """
The appeals came in overnight. Both directors have written, and neither of them is asking for what we expected.
Go on. I assumed Film A would want the trophy and Film B would want an apology.
Film A wants us to publish the viewing figures for every film, including the ones that came last. She says the others might have been treated exactly as she was.
That could embarrass quite a few people. We should have asked for their consent before we promised transparency.
We never promised it. We said the rules would be public, which isn't the same thing.
It's a fine distinction. A director reading that sentence could reasonably have understood it differently. And Film B?
He wants the random test, but he wants to choose the hour it runs. His audience is mostly online late at night.
In that case it wouldn't be random in any useful sense. We might have missed that if he hadn't put it in writing.
You could run it across a whole week, so every hour is covered.
We could have done that from the start. The question is whether there's time before the ceremony.
There isn't. The engraver could have changed the trophy last Friday, but not now.
Then let's separate the two things. The award stands, because it followed the published rule. The home page slot goes to the test.
And if the test shows the runner-up was far more popular?
Then we'll have learned that popularity and completion measure different things. We ought to have said so in the first announcement.
Are you prepared to write that? It sounds like an admission.
It is one. It would have cost us much less a month ago.
""", """What does the director of Film A want?~All viewing figures published~The trophy~An apology
What is wrong with Film B's request?~The test would not be random~It costs too much~It is too late to vote
What happens to the award?~It stays as it is~It is shared~It is cancelled
What does the speaker finally admit?~The first announcement missed something important~The figures were false~The vote was illegal""")

_part('zakhar-mikhail-next-6a', ('Kim', 'Ravi'), """
I've read your draft. Not once does it mention the warning.
What warning?
The one the night engineer sent in March. Only after I searched the old inbox did I find it.
You're joking. What did it say?
That two systems shared one socket and that anybody could unplug it by accident. He couldn't have been clearer.
Who did he send it to?
To a manager who left in April. No sooner had she gone than her inbox stopped being checked.
So at no point did anyone ignore it on purpose.
Perhaps not. But never before have I seen such a simple problem survive so long.
What we need, then, isn't a new rule about cables. It's a rule about what happens to messages when people leave.
Exactly. And not only should the inbox be forwarded, somebody should have to confirm they've read the open warnings.
Rarely does a handover include that. People give you their passwords and a cake.
Which is why I'd put it on the list in writing. Under no circumstances should it depend on memory.
The director still wants a name, though.
Then give him a role. The head of operations signs off every handover.
That happens to be the director's best friend.
In that case, only when the board sees the report should we send him a copy. I don't want it rewritten on the way.
It's risky. But so is another eleven minutes of black screen.
""", """What did the draft leave out?~An earlier warning~The cleaner's name~The length of the outage
Why was the warning not acted on?~The manager left and nobody checked her inbox~The engineer never sent it~The director deleted it
What new rule do they suggest?~Open warnings must be confirmed at handover~Cleaners must not work at night~Cables must be replaced
Who should sign off every handover?~The head of operations~The night engineer~The board""")


def inject(lid, sections_html, kit):
    """Добавить «Part 2» в раздел аудирования урока lid."""
    if lid not in PARTS:
        return sections_html
    names, turns, quiz = PARTS[lid]
    audio = [('fm'[i % 2], t) for i, t in enumerate(turns)]
    body = (kit.rubric('c', 'Part 2. Listen for the general idea first, then for details.', 'Часть 2. Сначала общий смысл, при втором прослушивании — детали.')
            + kit.listening(lid + '-audio2', audio, 'Part 2', names={'f': names[0], 'm': names[1]})
            + kit.deck('Part 2: check your answers', [kit.mc('%s-ln-%d' % (lid, i), q[0], q[1:]) for i, q in enumerate(quiz, 1)]))
    out = []
    for sid, label, html in sections_html:
        if label == 'Listening':
            i = html.rindex('</section>')
            html = html[:i] + body + '\n' + html[i:]
            html = html.replace('<span class="mins">%s</span>' % html.split('<span class="mins">')[1].split('</span>')[0], '<span class="mins">15 min</span>', 1)
        out.append((sid, label, html))
    return out
