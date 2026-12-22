"""One follow-up per active profile. Each block contains a header, lead-in,
glossary, dialogue, listening checks, reading, comprehension, grammar,
practice, speaking task and homework. The first choice is the key before kit shuffles.
"""
from kit import (Ids, bank, deck, ex_select, games_block, lesson, lines,
                 listening, mc, reading, rubric, section, send_box, vocab_of, ex_gaps, ex_order, say_list)


TASKS = {row[0]:row[1:] for row in (line.split('|') for line in """pelageya|Сравниваем два предмета с than. Выбираем один из группы с the. Cheap → cheaper → the cheapest. В big удвой g, в pretty замени y на i. Big → the biggest, pretty → the prettiest. Для expensive берём the most. Good меняется целиком — the best.|What do they buy for Grandma?|The red box is [bigger] than the blue box.~big|Of all three, this is the [prettiest] card.~pretty|This is the most expensive scarf|Which is cheaper, the cake or the scarf?|What is the best gift for a friend? Why?|Would you like one big gift or three small gifts?|You have £6. Buy two different gifts. Ask the prices.|A star is £1, a cake is £4 and a scarf is £9. Tell the buyer only when asked.|The cakes are gone. Offer a £3 book. Buy two different gifts with £6. Check the change.|How much is the cake?|It’s too much. Have you got a cheaper one?
mussa|Покажите на молоко. With milk — добавьте молоко. Without milk — оставьте чай без молока. На Milk? можно ответить Yes, please или No, thank you.|Milk? Yes or no?|С сахаром → Tea [with] sugar.~с|Без молока → Coffee [without] milk.~без|Tea with milk|Tea or coffee?|Milk?|Sugar?|Tea. No milk. Ask for tea.|Ask “Milk?” and “Sugar?”|No tea. Coffee or water? Swap.|Tea, please.|No, thank you.
alexey|Одна комната — Where is …? Несколько предметов — Where are …? В ответе поменяй порядок. The stairs are on the left. Для этажа используем on.|Where does Alex want to go?|Where [are] the stairs?~be|Room 8 is [on] the second floor.~предлог|Where is the lift|Where is your English book?|Is your room near the lift?|What is next to your desk?|Find Room 8 and the stairs. Ask two questions.|Room 8 is on floor two. The stairs are next to the café.|The lift is closed. Give a new route.|Where are the stairs?|Is it on the left?
irina|Начни с предмета. One bed → there is. Two beds → there are. В вопросе is или are выходит вперёд. С any во множественном числе спроси Are there any …?|What does the guest want?|[Are] there any towels?~be|There [is] a small desk.~be|Is there a quiet room|Do you like a big room or a small room?|What is there in your ideal room?|Is a view more important than a quiet night?|Ask about two rooms. You need two beds and a desk.|Room 5 has two beds but no desk. Room 7 has one bed and a desk. You can add a desk to Room 5.|Room 5 is taken. Offer an extra bed instead.|Are there any towels?|Is there a desk too?
varya|Too ставим перед признаком, если он мешает. Enough стоит после признака, но перед предметом. Big enough for us. Enough chairs for six.|What problem does the club have?|The hall is not big [enough] for us.~достаточно|We have [enough] paint for six posters.~достаточно|The music is too loud|Which club would you try?|When is a group too big?|How can a quiet person help?|You want to join but you cannot speak on stage. Ask about other jobs.|You need a host and a poster designer. Ask about skills before offering a job.|There is no paper. Plan a digital poster or another job.|Is it big enough?|Could I help with the posters?
olya|Уточни, можно ли посчитать единицы. A few slices, но a little bread. В вопросе how many относится к штукам, how much — к количеству продукта.|How many guests are coming?|We need a [few] cups.~несколько|How [much] butter is left?~сколько|We have a little milk|What is in your fridge?|Which snack can you make in five minutes?|What can you share with friends?|Ask for breakfast for two. One person wants fruit and one wants toast.|You have two apples, a little butter and three slices of bread. Ask how much they need.|There is no butter. Offer a little jam. Agree on portions.|How much milk is left?|Could we have a few slices?
efim|Если названо законченное время, ставь Past Simple. Для результата сейчас подойдут have или has и третья форма. Сравни I found it yesterday и I’ve just found it.|What looks strange in the video?|I [saw] it last night.~see|She has just [written] a comment.~write|Have you ever edited a video|What have you filmed this week?|When did you last edit a photo?|What can make a video look real?|You filmed a cup falling yesterday. You have already reversed the clip. Keep the trick secret at first.|Ask what happened yesterday and what has changed since then. Guess the trick.|A shadow moves backwards. Explain the clue without showing the video.|When did you film it?|Have you changed the speed?
vladimir|Для согласованного плана используй am, is или are и глагол с -ing. В вопросе поставь be перед человеком. Укажи день и час, чтобы отличить план от действия сейчас.|What needs to be arranged?|We [are] meeting at noon.~be|Is Dan [joining] us tomorrow?~join|Are you working on Friday|When are you finishing today?|Who are you meeting this week?|What time works for a short call?|Your free slots are 12:00 and 15:00 London time. Ask for a call.|Your clock is two hours ahead of London. You are free from 16:00 to 18:00 local time.|The late call moves 30 minutes later. Confirm both local times.|Are we meeting at three?|Is that your time or mine?
vika|For отвечает на «как долго», since указывает начало. Для ситуации, которая продолжается, используй have или has и третью форму. I’ve known him since May.|Who is Ben?|Ben has waited [since] Monday.~точка отсчёта|He has lived here [for] six months.~период|How long has Ben been here|What would you take to an island?|How long have you had your favourite book?|Which clue would you trust?|You saw a boat on Monday. You have been on the island for a year. Answer only what you are asked.|Ask when the boat came and how long the witness has lived here. Decide if the story helps.|A second witness saw the boat on Tuesday. Can both be right?|How long have you been here?|Have you seen it since Monday?
sasha|Would you mind + -ing checks for an objection. No, not at all means yes to the request. Could you takes the base verb. Give a reason and offer an alternative.|What problem would closing on Fridays cause?|Would you mind [covering] lunch?~cover|Could you [swap] shifts?~swap|Would you mind starting early|What makes a request sound fair?|How would you turn down an extra shift?|Who gains most from a shorter week?|You need cover on Monday mornings. Friday afternoons are quiet.|You need Monday mornings off but can work Friday afternoons. Find out when help is needed.|A colleague offers Monday mornings in exchange for Fridays. Confirm all three shifts.|Would you mind covering Monday?|I’m afraid I can’t. Could we swap?
yulia-k|Choose the past point first. Use had + past participle for an event completed before that point. Had stays the same for every subject. Use Past Simple for the next event.|Why was the timing important?|By noon she had [gone] home.~go|I [called] at six yesterday.~call|They had already closed the studio|Have you ever missed a lucky chance?|What had you done before your last interview?|Which detail makes a story surprising?|You missed the first call because you had left your phone in a taxi. Reveal the taxi only when asked.|Find out why the caller was late and what happened first. Introduce the story in two lines.|A driver had sent a message before the second call. Insert it in the right place.|What had happened before that?|By the time I called back, they had left.
olya-b1|Keep the question word but put the subject before the verb. Remove do or did. Use if or whether for yes or no questions. Change pronouns to match the speaker.|What do they hope to find?|She asked where I [worked].~work, past|He asked [whether] I knew Vera.~use whether|She asked where the key was|Which old object would you keep?|Who knows your family stories best?|What question would you ask a stranger in an old photo?|You found a map in a coat. Ask where the station was and if the bridge still exists.|The station was beside the mill. The bridge is gone. Answer and report both questions to a relative.|Your relative remembers a second bridge. Ask for a landmark and report the answer.|Do you know where the bridge was?|She asked if it was still there.
sasha-b1|Count finished results with have + past participle. Highlight ongoing effort with have been + -ing. A time period alone does not determine the form. Ask whether the number or the activity matters.|What habit are they testing?|I have [made] six meals.~make|We have been [tracking] costs.~track|How long have you been cooking|Which habit have you been changing?|What have you achieved so far?|How would you measure success without money?|You have cooked 24 dinners in 30 days. You have been saving receipts but lost six.|Interview the cook. Distinguish meals cooked from money saved. Suggest a headline.|A friend paid for ingredients twice. Revise any savings claim.|How many meals have you made?|How long have you been keeping records?
ekaterina|A defining clause tells us which person or thing. Who replaces a person, which a thing, where introduces a place with an activity, whose shows possession. Avoid repeating the subject after who.|Which problem could a new job solve?|A guide [whose] bike is red.~possession|A room [where] we can rest.~place|We need someone who listens|Which job should exist in your town?|What skill is hard to test in an interview?|What requirement would you drop?|You need someone who can map quiet streets and work outdoors. Ask for evidence.|You know the area and take clear photos but cannot draw maps. Ask about tools.|The team can lend a mapping app. Rewrite one requirement and decide who qualifies.|We need someone who knows the area.|Could I show you a place where it gets noisy?
iola|Make the object the new subject. The tense and number go on be. Keep the main verb in its past participle form. Staff clean the taps → The taps are cleaned. Add by only if the agent matters.|What change are they testing?|The filter was [chosen] yesterday.~choose|Results will [be] shared on Monday.~missing auxiliary|The bottles are washed daily|Where is drinking water available at school?|How should students be told about a broken tap?|What would make a trial fair?|You can inspect one tap each morning. You need a clear way to report faults.|You can count bottles on two days. Ask who will clean the tap and when results will be shared.|The tap breaks on day two. Agree on a backup and announce what will be changed.|How often is it checked?|The results will be shared on Friday.
milana|Use to + verb to describe a person’s goal. Use for + -ing to name the usual function of a tool. A tool for opening jars can also be used to hold a door open.|What was the invention meant to do?|I came to [test] it.~test|A tool for [cutting] paper.~cut|We built it to save space|What do you use in an unusual way?|When is a failed idea useful?|What would you display in a museum of mistakes?|Your folding cup was designed to save space. It leaks at the base. You can change one part.|You need a cup for carrying hot tea. Ask what it was built for and test the design on paper.|The new base adds weight. Decide which visitor can still use it.|What is this part for?|We added it to stop leaks.
marina|Use was or were + -ing for the scene in progress, Past Simple for the event that interrupts it, and had + past participle to step further back. Return to Past Simple to move forward.|What is uncertain about the photograph?|While I was [packing], I found it.~pack|Someone had [hidden] it years earlier.~hide|The phone rang while I was packing|What helps you date a photo?|What were you doing when you last found something unexpected?|How can two memories disagree?|You found a photo while moving a desk. A neighbour had left a note under it. Reveal the note only if asked.|Ask what was happening and what had happened earlier. Retell the three events.|The note was meant for another family. Invent a new ending and label it as a guess.|What were you doing at the time?|I’d already seen that face.
ksenia|Say can introduce the message directly. Tell needs a listener. In a past report, is often becomes was and saw can become had seen. Track who I and my refer to before changing tense.|Which detail could identify the bag?|She [told] us it was hers.~tell, past|He had [seen] a label.~see|He said the bag was green|What would identify your bag?|Why might honest witnesses disagree?|Which detail should a clerk keep private?|You saw a green case with a white ribbon. You did not see the owner. Answer questions.|A customer described a blue case with a white ribbon. Ask the witness and report the mismatch.|The owner produces a photo of a green case. Decide what else to verify.|What exactly did she say?|She told me she had seen a ribbon.
alina-2|For a possible future, use if + present and will + verb for the result. When treats an event as expected. As soon as stresses immediate action. Keep the present in the time clause even when it comes last.|What could disrupt their plan?|If we [lose] time, we’ll skip the break.~lose|We’ll start when she [arrives].~arrive|We will start as soon as everyone arrives|What will you do if a teammate is late?|When is a backup plan essential?|What will happen if you skip the break?|You have twenty minutes and need two eight-minute rounds. Decide how to use four spare minutes.|You need two minutes for instructions and two for feedback. Ask when each starts.|The room opens three minutes late. Keep the end time fixed and explain which activity will change.|What will we do if the room is locked?|We’ll start as soon as it opens.
zakhar-mikhail|Separate observation from inference. May have + past participle leaves alternatives open. Appears to have points to evidence. If the subject received the action, use to have been + past participle. A lack of proof does not prove the opposite.|What could neither witness verify?|The clip may have [been] edited.~passive auxiliary|She appears to have [left] early.~leave|The sound may have been edited|When does confidence distort memory?|Which missing detail would change your bid most?|What would justify retracting a headline?|You have a photo of the winner at the edge of the stage. Your clock may be fast. Disclose the timing issue when asked.|You have applause on tape, then a voice saying she is gone. Ask what the photo can establish. Draft a joint headline.|The speaker meant an assistant. Reverse roles and challenge the strongest remaining inference.|What would rule that out?|The recording appears to have been cut.
dmitry|Map cause and consequence separately. An unreal past cause uses had + past participle with would + verb for a current result. An unreal current condition takes a past form with would have + past participle for a missed past outcome.|What does the team risk losing?|If we had tested it, we would [know] now.~know|If we were faster, we would have [met] yesterday’s deadline.~meet|We would be ready now if we had tested it|Which past decision still limits your options?|What would you have done differently with today’s tools?|How much uncertainty warrants a delay?|A delay costs £600. The campaign can be moved once. Ask for the estimated failure cost.|A failure costs £3000. Your estimate is one chance in four. Explain what you would know if you had run another test.|The risk estimate drops to one in ten. Recalculate expected loss and defend a revised decision.|What would we know by now?|If our tools were better, we would have spotted it.
alexey-b2|Although introduces a clause. Despite takes a noun or -ing form. Even if tests a hypothetical concession. Choose whether the objection is a confirmed fact or only a possibility before choosing the linker.|What could mislead visitors?|Despite [being] a copy, it sold well.~be|[Although] it was labelled, visitors complained.~although or despite|We can disclose the source even if we disagree|When is a replica worth displaying?|What does a label owe its audience?|Could transparency make an exhibit more attractive?|You can prove the object is a replica but the maker is unknown. Seek a precise label.|You want visitors to understand why the replica matters. Ask which facts can be verified.|A donor requests the word original. Agree on a truthful alternative in twelve words.|Even if the donor objects, what must stay?|Despite its age, it is a replica.
pasha|Choose the pattern required by the reporting verb. Admit takes -ing, refuse takes to + verb and insist takes on + -ing. A report can exaggerate intention. Distinguish declining a request from denying an allegation.|Which part of the interview is contested?|She refused [to] appear.~missing particle|He insisted on [checking] the tape.~check|They admitted missing the warning|Which reporting verb sounds most judgemental?|When does editing change the meaning of consent?|How much context does a trailer need?|The operator agreed to audio only and admitted feeling afraid. Ask for a cut that respects both facts.|You have dramatic footage and need a short trailer. Establish what the operator authorised.|Permission for audio is withdrawn. Propose a silent sequence and report the decision accurately.|What did she actually agree to?|She insisted on checking the final cut.
darya|Move the point of contrast into focus. What + clause + is or was introduces the key idea. It was + focus + that or who singles out a cause or person. Keep the rest of the sentence consistent with the facts.|Whose contribution is being missed?|What the class needs [is] time.~be, present singular|It was the noise [that] distracted us.~link with that|What she needed was a pause|What counts as participation besides speaking?|How could a score change behaviour?|Whose voice might your solution still exclude?|You recorded two spoken answers and six written ideas. Argue for a transparent score.|You know four classmates used those ideas. Ask how influence is measured and propose an alternative.|The class rejects public rankings. Agree on two private indicators and emphasise the key change.|What matters most is the effect.|It was the written note that changed my mind.""".splitlines())}


CONTEXT = {row[0]:row[1:] for row in (line.split('|') for line in """pelageya|The blue _ sells scarves.|We play games at the school _.|Put this _ around your neck.|My hands are cold. I need _ gloves.|It only costs £1. It’s very _.|Win the game and get a _!
mussa|Чай → _|Кофе → _|Белое молоко → _|Сахар → _|Вода → _|Tea, _.
alexey|Meet me at the main _.|Take the _ to floor ten.|Walk up the _.|The café is _ the lift, right beside it.|The bank is _ the hotel, across the street.|Room 6 is on the first _.
irina|Step outside onto the _.|We have a sea _.|No noise here. It’s _.|Is a room _ tonight?|Swim in the hotel _.|Use the _ to open your door.
varya|Can I _ your club?|Put the _ on the wall.|Where can I _ for the show?|I’m too _ to speak in public.|Our last practice is the dress _.|The actors walk onto the _.
olya|Use _ to make bread.|Spread _ on toast.|Cut a _ of bread.|Open a _ of jam.|How many eggs are _ after breakfast?|Can I take your _?
efim|Play the short video _.|Stop at the very first _.|To show the end first, _ the video.|Please _ it to our class site.|Use this app to _ the sound.|The shadow gives us a _.
vladimir|I work the night _.|Can you _ for me on Friday?|Are you _ at noon?|Can we _ the call to Tuesday?|Send a calendar _.|Please _ your booking by email.
vika|The waves reach the _.|The animal with horns is a _.|He works on a ship. He is a _.|Where can I _ this treasure?|I believe him. I _ him.|We row a small _.
sasha|Let’s test it in a two-week _.|Monday is my _.|Too many tasks increase our _.|Friday is the final _.|Staff answered an anonymous _.|It’s hard to _ a generous offer.
yulia-k|The radio host thanked the _.|She sang at the _.|Don’t _ the two phone numbers.|Did you _ their conversation by accident?|Do you _ this voice?|I missed my _ to sing.
olya-b1|The coat has a silk _.|Put the letter in an _.|The way she writes is familiar. I know her _.|The wax _ was broken.|The sender forgot to include a _.|Ask for _ before opening it.
sasha-b1|We ordered a _ instead of cooking.|We ate yesterday’s _ for lunch.|Can you _ the plan for a month?|I want to _ sugar without giving it up.|Keep the _ to prove what you paid.|Bake a _ of biscuits.
ekaterina|The company advertised a _.|Each _ gets an interview.|Trees provide _ on hot days.|Ask a local _ who lives here.|A driving licence is a job _.|Where can I _ for the job?
iola|Can I _ my bottle here?|Turn off the _ after use.|Wait in the _ behind me.|Please complete the student _.|Reusable bottles reduce plastic _.|Keep a _ bottle in your bag.
milana|Test the first working _.|Water escapes through a tiny _.|Hold the cup by its _.|The model is on _ in the hall.|How can we _ this design?|The main _ is its weight.
marina|The colours have _ over time.|Read the _ below the photo.|Who is standing in the _ behind us?|Can I order a paper _ of this photo?|Did you _ the date in the corner?|Who does this photo _?
ksenia|The only _ saw the thief.|Pack your clothes in a _.|Write your name on the luggage _.|The train leaves from _ six.|Keep your personal _ with you.|Show your ticket to _ your bag.
alina-2|If this fails, we need a _.|Let’s _ two teams.|Check the sound _ before the show.|Can everyone _ in the game?|We might _ time before the last round.|Book the room _ to avoid delays.
zakhar-mikhail|Can we trust this source? Is it _?|The camera recorded raw _.|A leading question can act as a _.|These two statements _ each other.|What do you _ about the ending?|Can you _ your claim with evidence?
dmitry|Speed versus accuracy is a _.|We need a _ to restore the previous version.|Can you _ the total cost?|Don’t _ the hidden costs.|Keep a _ fund for emergencies.|What was the final _ of the vote?
alexey-b2|The painting’s _ to a famous artist is disputed.|The ownership history is its _.|Several assistants worked in the artist’s _.|The dealer must _ any conflict of interest.|The original is safe. This is a _.|A technically true caption can still be _.
pasha|Her first-hand _ differed from the report.|The call that changed everything was a _.|How did the film _ the crew?|Please _ my name from the credits.|He was _ to speak at first.|Did they _ checking the final edit?
darya|We need a fair measure of class _.|Let pupils _ their answers before speaking.|A short question can be a useful _.|Feedback from a classmate is _ feedback.|Fear can be a _ to speaking.|Who would like to _ and speak next?""".splitlines())}


def build_one(block):
    (head, warm, lexicon, script, heard, article, read, rule, drills,
     speaking, homework) = block.strip().splitlines()
    owner, code, level, title = head.split('|')
    lid = owner + '-winter26'
    prefix = 'w26-' + owner
    ids = Ids(prefix)
    starter = level == 'A0'
    basic = level.startswith('A')
    advanced = level == 'B2'
    first, second, *turns = script.split('|')
    topic, explanation, example = rule.split('|')
    mission, support, phrases = speaking.split('|')
    words = [tuple(w.split(':')) for w in lexicon.split(';')]
    contexts = CONTEXT[owner]
    cards = [(w, '', r, line.replace('_',w), '') for (w,r),line in zip(words,contexts)]
    meta = dict(id=lid, owner=owner, code=code, title=title, level=level,
                category=title, minutes='25 min' if starter else '60 min',
                grammar=topic, date='2026-12-15', draft=False,
                hwSection=prefix + '-hw-prep',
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
        + (reading('Запомни три шага', 'Выбери группу, найди признак и назови победителя.', ['£1, £4, £9 → cheap → The star is the cheapest.', 'Не добавляй most к слову с окончанием -est. Скажи the cheapest или the most expensive.', 'Что дороже торта? Что дороже всего? Задай оба вопроса продавцу.']) if owner == 'pelageya' else '')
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
                  ['Tea or coffee? • With milk?'] if starter else ['I wear it around my neck. What is it?', 'You can win it. What is it?', 'Now choose another word. Give two clues.'] if owner=='pelageya' else [contexts[0].replace('_',words[0][0]),contexts[2].replace('_',words[2][0])]))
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
             ['Who would you buy a present for?', 'Is the most expensive gift always the best?', 'What can you buy for £5 at this fair?'] if owner=='pelageya' else
             ['What about you?', 'What else do you need?', 'Can you show me another way?'] if basic else
             ['Whose perspective is missing?', 'What would be a convincing counterexample?', 'Which detail could you remove without changing your decision?'] if advanced else
             ['Which part of the story surprised you?', 'What would you ask '+first+'?', 'How would you change the ending?']))
        + ('' if starter else reading('Follow up',lang('Задай ещё один вопрос по ответу.', 'Summarise the answer before challenging it.'),
            ['Why? • Can you show me? • And you?' if basic else 'What evidence would reverse your position? • What assumption are we making?' if advanced else 'What happened next? • Could you give me an example? • Would that always work?'])))
    add('mission','Pair task','Find out and agree',mins(7,3),
        reading('A + B',lang('Ученик — A, учитель — B. По очереди посмотрите свою карточку и закройте её. Спросите друг друга о том, чего не знаете.', 'Work with a partner or your teacher. Read only your own card and close it. Ask for the missing information. On a shared screen, take turns looking away.'),[
            'Сделайте заказ и проверьте его.' if starter else lang('Договоритесь и повторите решение вслух.', 'Agree on one answer. Explain which detail from your partner changed your first idea.')])
        + reveal('A',[arole]) + reveal('B',[brole])
        + (reveal('Проверка после покупки', ['A cake and a star cost £5. You have £1 left.','После замены торта на книгу проверь сдачу ещё раз.']) if owner == 'pelageya' else '')
        + lines(z,[lang('Что мы решили…','We agreed that…')]))
    add('retry','Feedback','Try again',mins(7,3),
        reading('First attempt', lang('Повтори удачную реплику. Вместе с учителем исправь одну фразу.', 'First check that you understood each other. Quote one useful line, then repair one unclear sentence together.'),[cue,reply])
        + reading('New situation',lang('Поменяйтесь ролями. Сыграйте ещё раз без подсказок.', 'Swap roles. Hide your notes. Repeat the task with this change.'),[twist])
        + (reveal('Сверь сдачу после диалога', ['A book and a star cost £4. You have £2 left.']) if owner == 'pelageya' else '')
        + lines(z,[lang('Теперь я могу сказать…','My improved line…')])
        + rubric('c','Check',lang('Получилось спросить, понять ответ и ответить самому? Повтори трудную часть.', 'Award one point each for a real question, an accurate paraphrase and a clear outcome. Repeat any missing move.')))
    if owner == 'pelageya':
        add('bridge', 'Warm-up', 'Two or three?', '4 min',
            reading('🧸 Bear £7   ·   🐰 Rabbit £5   ·   🐭 Mouse £2', 'Закрой мышку ладонью. Сравни две игрушки. Теперь открой все три.', [
                'The rabbit is cheaper than the bear. Which toy is the cheapest of all three?',
                'Point to a toy. Say its price. Your teacher says the wrong price. Correct it politely.'])
            + ex_select(z, [('The bear is', 'more expensive', ['more expensive','the most expensive'], 'than the rabbit.'),
                            ('The mouse is', 'the cheapest', ['cheaper than','the cheapest'], 'of the three.')])
            + rubric('b','Choose a toy for a friend. Why this one?', 'Выбери игрушку для друга. Скажи I like the … because it is …'))
        add('fair', 'Listening 2', 'The missing bag', '5 min',
            rubric('a','Which bag does the girl buy?', 'Сначала послушай и назови цвет. Во второй раз запомни две цены.')
            + listening(prefix+'-bags', [
                ('f','Can I have the biggest bag, please?'), ('m','The big red one? Sorry, we have no red bags today.'),
                ('f','Oh! How much is the blue bag?'), ('m','It’s four pounds. The yellow one is two pounds.'),
                ('f','I have three pounds. The yellow one, please.'), ('m','Here you are. And here’s one pound back.')],
                'At the bag stall',names={'f':'Mia','m':'Sam'})
            + deck('Listen and choose', [mc(z('m'),'Which bag does Mia buy?', ['Yellow','Red','Blue']),
                mc(z('m'),'How much is the blue bag?', ['£4','£2','£3']),
                mc(z('m'),'How much money does Mia have at the end?', ['£1','£2','£3'])])
            + rubric('b','Now you have £5. Ask for a different bag.', 'Поменяйтесь ролями. У тебя теперь £5. Закажи другую сумку и проверь сдачу.'))
        add('challenge','Grammar game','Beat the seller','Bonus · 7 min',
            reading('🧸 £7   ·   🐰 £5   ·   🐭 £2','Продавец путает цены. Исправь его и назови самый дешёвый подарок.',[
                'Seller • The bear is cheaper than the rabbit. The mouse is the most expensive toy.',
                'You • Wait! The bear is … The mouse is …'])
            + ex_gaps(z,[('The bear is','more expensive','than the rabbit.','expensive'),('The mouse is the','cheapest','toy.','cheap'),('The rabbit is','cheaper','than the bear.','cheap'),('The bear is the','biggest','toy in my shop.','big'),('This is the','best','present for me.','good')])
            + reveal('Check · Проверь себя',['more expensive · cheapest · cheaper · biggest · best'])
            + rubric('b','Now you are the seller.', 'Нарисуй три игрушки и придумай цены. Скажи две правдивые фразы и одну неверную. Учитель ищет ошибку.'))
        add('magic','Guessing game','My secret present','Bonus · 5 min',
            reading('⭐ £1   ·   🍰 £4   ·   🧣 £9', 'Загадай подарок. Не показывай его. Отвечай только Yes или No.', [
                'Is it cheaper than the cake? Is it the most expensive gift? Is it warm?',
                'Now give two clues. Your teacher guesses. Swap. Can you guess in two questions?'])
            + reveal('Three clues · Проверь себя', ['The cheapest → the star. More expensive than the star but cheaper than the scarf → the cake. The warmest → the scarf.']))
    extension = ('Which claim is least well supported? Suggest a second explanation and one way to test it.'
                 if advanced else 'Which detail matters most? Quote the line and explain your choice.')
    add('read', 'Reading', 'A closer look', mins(8, 3),
        reading(title, 'Найдите в тексте подсказки к ответам.' if basic else 'Use the text to check your assumptions.', article.split(' // '))
        + quiz(read) + ('' if basic else rubric('c', extension) + lines(ids, ['Evidence…', 'My interpretation…'])))
    if owner == 'pelageya':
        add('shop', 'At the fair', 'Three stalls, two shoppers', 'Bonus',
            reading('⭐ £1 · 🍰 £4 · 🧣 £9', 'Выберите подарок по подсказке. Затем придумайте свою загадку.',
                    ['Anna: I have £5. I want the most expensive thing I can buy.',
                     'Tom: I want two different things for exactly £10.',
                     'Grandma: I want something warmer than a paper star.'])
            + quiz('What can Anna buy?~A cake~A scarf~Only a star / What does Tom buy?~A scarf and a star~Two cakes~A scarf and a cake / What is best for Grandma?~A scarf~A cake~A star')
            + rubric('a', 'Say it like a chant. Cheap, cheaper, the cheapest! Good, better, the best!', 'Повторите в ритме. Продолжите со словами warm и big.'))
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
    route = 'start bridge words lex listen read grammar lab voice fair discuss mission retry review talk shop challenge magic games hw-prep'.split()
    secs.sort(key=lambda item:route.index(item[0][len(prefix)+1:]))
    data, html = lesson(meta, {}, secs, code + ' · Iris School', warm, [level, topic, meta['minutes']])
    return data, html, vocab_of(cards)


def build():
    return [build_one(block) for block in UNITS.strip().split('\n###\n')]


UNITS = """
pelageya|3B|A1–A2|The Best Stall at the Fair
🎁 £6 • 🍪 £3 • 🧣 £9. Which present is cheaper than the scarf? Which is the cheapest of all three?
stall:лавка;fair:ярмарка;scarf:шарф;warm:тёплый;cheap:дешёвый;prize:приз
Anna|Tom|Look, Tom! Three stalls. Which one is the best?|The red stall has the biggest cakes. I love cakes!|But we need a present for Grandma. She loves warm things.|Look at the blue stall. This green scarf is beautiful.|It’s the most expensive scarf here. It’s nine pounds.|We have ten pounds. Let’s buy it!
Who is the present for?~Grandma~Tom~Anna / What colour is the stall with the scarf?~Blue~Green~Red
The fair has three prizes. The yellow stall wins a prize for the cheapest gifts. Its little stars are only one pound each. The blue stall wins a prize for the warmest scarves. The red stall has the best cakes. // Anna buys the green scarf. Tom buys one little star with the last pound. At home, Grandma puts the star on the scarf. “Two presents in one!” she says.
Which stall sells stars?~Yellow~Blue~Red / How much money is left?~Nothing~One pound~Two pounds
Superlatives|Сравните два предмета с than. Чтобы выделить один из трёх и более, поставьте the перед формой на -est. Для длинных слов используйте the most. Запомните good → the best.|This scarf is warmer than that one. It is the warmest of the three.
The star is [cheaper/cheapest] than the scarf. / It is the [cheapest/cheaper] gift of all. / This is the [biggest/bigger] of the three cakes. / It’s the [most beautiful/beautifulest] scarf of all. / Which stall has the [best/goodest] cakes?
You have £10. A star is £1, a cake is £4 and a scarf is £9. Buy two different presents. Your teacher is the seller.|Узнайте цены, сравните подарки и объясните выбор. Затем поменяйтесь ролями. Теперь у вас всего £5.|How much is …? • Which is the cheapest? • I’ll take …
Draw three gifts. Add prices and write four sentences. Compare two gifts, name the cheapest and say which one you like best.
###
mussa|S6|A0|Tea or Coffee?
☕ Tea? Coffee? Say yes or no. • Скажите, что вы хотите.
tea:чай;coffee:кофе;milk:молоко;sugar:сахар;water:вода;please:пожалуйста
Guest|Host|Hello!|Hello! Tea or coffee?|Tea, please.|Milk?|No, thank you.|Sugar?|Yes, please.|Here you are.
Tea or coffee?~Tea~Coffee~Water / Milk?~No~Yes~Two cups
Room 1 • Tea with sugar. No milk. // Room 2 • Coffee with milk. No sugar. // Room 3 • Water, please.
Room 2?~Coffee~Tea~Water / Water?~Room 3~Room 1~Room 2
With or without|With значит «с», without — «без». Вежливая просьба заканчивается словом please. Отказ — No, thank you.|Tea with milk, please. Coffee without sugar, please.
С молоком → Tea [with/without] milk. / Без сахара → Coffee [without/with] sugar. / Да, пожалуйста. Yes, [please/no]. / Нет, спасибо. No, [thank you/yes].
Guest: Tea, please. Host: With milk? Guest: Yes, please.|Покажите на один из трёх заказов. Произнесите его по памяти. Поменяйтесь ролями или запишите обе роли.|Tea or coffee? • With sugar? • Here you are.
☕ Say two orders. • Запишите голосом два заказа. Один с молоком, другой без сахара. Напишите их по образцу.
###
alexey|1C|A1|Where Is Room Six?
You are at a conference. Ask for the café and Room 6.
entrance:вход;lift:лифт;stairs:лестница;next to:рядом с;opposite:напротив;floor:этаж
Emma|Alex|Hi Alex! Are you at the entrance?|Yes. Where is Room Six?|It’s on the first floor, next to the lift.|Is the café there too?|No, it’s opposite the entrance. Raj is there.|Great. Coffee first!
Where is Alex at the start?~At the entrance~In Room 6~At home / Who is in the café?~Raj~Alex~Emma
Welcome desk • Ground floor. The café is opposite the entrance. The toilets are next to the stairs. // First floor • Room 6 is next to the lift. The meeting is at ten. Room 7 is opposite Room 6. The English club meets there at eleven.
Where is the English club?~Room 7~Room 6~Café / What time is the meeting in Room 6?~Ten~Eleven~Six
Place and be|Для одного места используйте Where is …? Для нескольких — Where are …? Этаж указываем с on.|Where are the stairs? The lift is on the first floor.
Where [is/are] the lift? / Where [are/is] the toilets? / Room 6 is [on/in] the first floor. / The café is next [to/at] the desk.
Draw a small office with a café, two rooms and a lift. Your partner cannot see it.|Объясните, где что находится. Сравните рисунки. Затем найдите две ошибки в описании партнёра.|Excuse me, where is …? • It’s opposite … • Is it next to …?
Write a welcome message for Raj. Include the room, the floor, the meeting time and a place for coffee.
###
irina|1C|A1–A2|A Room with a View
A guest at the Sunrise wants a quiet room. What two questions can you ask?
balcony:балкон;view:вид;quiet:тихий;available:свободный;pool:бассейн;key:ключ
Anna|Guest|Welcome to the Sunrise. How can I help?|Is there a room with a sea view?|Yes, there’s one on the second floor. It’s above the pool.|Are there any quiet rooms? My baby sleeps in the afternoon.|There are two near the garden. One has a balcony.|The garden sounds perfect. Can I have the room with a balcony?
What is above the pool?~The sea-view room~The garden~The restaurant / What matters most to the guest?~Quiet~Swimming~Breakfast
Room 21 has a sea view. There is music at the pool from two to four. // Room 12 is near the garden. There is a balcony but there are no chairs on it. Room 14 is next door. It has two beds and no balcony. Anna asks a colleague to bring a chair to Room 12.
Which room fits the request?~12~14~21 / What is missing on the balcony?~A chair~A key~A bed
There is and there are|Один предмет — is, несколько — are. В вопросе ставим is или are перед there. Для вопроса во множественном числе пригодится any.|Is there a balcony? Are there any chairs?
There [is/are] a key here. / [Are/Is] there any rooms? / There [aren’t/isn’t] any chairs. / [Is/Are] there a pool?
Your guest wants a quiet balcony. Now Room 12 is unavailable. Offer two options and ask what matters more.|Уточните пожелания гостя и предложите компромисс. Поменяйтесь ролями.|There’s a … • There aren’t any … • Would you like …?
Write a short reply to a guest. Describe two rooms, mention one problem and ask a question.
###
varya|4A|A2|The Club Nobody Chose
Lucy is new at school. Which club would help her meet people? Give Tim one piece of advice.
join:вступить;poster:плакат;sign up:записаться;shy:застенчивый;rehearsal:репетиция;stage:сцена
Lucy|Tim|I want to join the drama club, but I’m too shy to act.|You could paint the scenery. Are you good at drawing?|Yes! But the poster says they have enough artists.|That’s last year’s poster. The new one is by the library.|Look, they need two people! Is it too late to sign up?|No. The first rehearsal is tomorrow.
Why does Lucy hesitate?~She is shy~She dislikes art~She has no time / Where is the new poster?~By the library~On stage~In the café
The drama club needs two artists. The room is big enough for ten people, but today only three students arrive. Tim offers to help. The paintbrushes are too small for the big trees on the wall, so Lucy makes trees from green paper instead. // After rehearsal a younger student asks to join. Lucy shows him how to cut out leaves.
How many students arrive at first?~Three~Ten~Two / Why does Lucy use paper?~The brushes are too small~There is no wall~Tim dislikes trees
Too and enough|Too ставим перед прилагательным, enough после него. Перед существительным используйте enough + noun.|The brush is too small. The wall is big enough. We have enough paper.
It is [too/enough] late to start. / Is the room big [enough/too]? / We have [enough/too] chairs for everyone. / I’m not brave [enough/too] to act.
Invite a shy classmate to join your club. Find a job they can do. Then the room becomes too small for everyone.|Обсудите два решения. Выберите одно и объясните почему.|You could … • It’s too … • We have enough …
Design a club poster in five sentences. Say who can join, what you need and what is too difficult for beginners.
###
olya|2B|A2|The Midnight Menu
Anna and Kate are planning a New Year café. What can they make without an oven?
flour:мука;butter:масло;slice:ломтик;jar:банка;left:оставшийся;order:заказ
Anna|Kate|How many guests are coming tonight?|Eight. We have a little butter but no flour.|Then we can’t bake a cake. How much fruit is left?|A few apples, six oranges and a jar of cherries.|Let’s make fruit cups. Do we have enough glasses?|There are only five. I’ll borrow three more.
How many guests are coming?~Eight~Five~Six / What will Kate borrow?~Glasses~Oranges~Flour
Each fruit cup needs half an orange and one spoon of cherries. The jar has ten spoons of cherries. Anna makes eight cups. // Two more guests arrive. Kate has enough fruit, but she has no clean glasses left. She puts the last two portions in small bowls.
How many oranges do eight cups need?~Four~Eight~Six / Why does Kate use bowls?~No clean glasses~No cherries~No spoons
A few and a little|A few сочетается с предметами, которые можно посчитать. A little — с веществами. В вопросах используйте how many или how much.|A few apples, a little juice. How much juice is left?
We have [a few/a little] bowls. / Add [a little/a few] butter. / How [many/much] slices? / How [much/many] flour?
Make a café order for four people. Your partner has a little milk, a few apples and no sugar. Change your order together.|Узнайте, что осталось, и предложите замену двум продуктам.|How much …? • How many …? • We could use … instead.
Write a shopping list and six lines of dialogue. Use a little, a few, how many and how much.
###
efim|1G|A2|The Video That Went Backwards
A clip shows a plastic cup jumping back onto a table. What happened before filming?
clip:ролик;frame:кадр;reverse:обратить вспять;upload:загрузить;edit:редактировать;clue:подсказка
Sofia|Max|Have you seen the new science fair video?|Yes. The cup flies up and the water goes back inside. How did you do it?|We filmed a plastic cup falling onto a soft mat. Then we played the clip backwards.|Have you uploaded the original yet?|No. I’ve just added a clue to the last frame.|Let me guess. Is it the clock on the wall?
What was the cup made of?~Plastic~Glass~Paper / What has Sofia just added?~A clue~Music~A second cup
Max has watched the clip three times. Yesterday he noticed that the clock went from 4:10 to 4:09. Today he has spotted something else. A girl in the background is walking backwards. // Sofia has already posted a poll. Most viewers chose “magic”. She hasn’t shared the original yet because the poll closes at six.
What did Max notice yesterday?~The clock~The girl~The poll / Why is the original still private?~The poll is open~The file is missing~Max deleted it
Present Perfect and Past Simple|Опыт и результат сейчас — have или has + третья форма. Конкретное время в прошлом — Past Simple.|I’ve seen it twice. I saw it yesterday.
I have [seen/saw] it twice. / She [posted/has posted] it yesterday. / Max has just [found/find] a clue. / [Have/Did] you edited it yet?
Pitch a harmless video trick. Your partner asks what you have already done and when you did it. Reveal the clue at the end.|Включите два вопроса о результате и два о времени.|Have you ever …? • When did you …? • I haven’t … yet.
Write a six-sentence behind-the-scenes post. Include yesterday, already, just and yet.
###
vladimir|1G|A2|Who Is Covering Friday?
You are travelling on Friday. A client wants a call at four. What details do you need?
shift:смена;cover:подменить;available:свободный;move:перенести;invite:приглашение;confirm:подтвердить
Sarah|Ben|Are you working from home on Friday?|No, I’m taking the train at three. Can you cover the four o’clock call?|I’m meeting a client until half past four. Could we move the call to five?|The customer is leaving at five. What about the morning?|I’m free at eleven. Are you joining us?|Yes, I am. I’ll send the invite now.
When is the train?~Three~Four~Five / What time do they agree on?~Eleven~Five~Half past four
Friday update. The customer is joining from London at eleven London time. Our office clock is two hours ahead of London. The call takes thirty minutes. // Ben needs an hour to reach the station. His train leaves at three local time. Sarah is sending the notes after the call.
When does the call start in the office?~13:00~11:00~15:00 / Who is sending notes?~Sarah~Ben~The customer
Fixed arrangements|Для согласованного плана используйте am, is или are + глагол с -ing и время. В вопросе перенесите am, is или are в начало.|We’re meeting at eleven. Is Sarah joining us?
We [are/is] meeting on Friday. / Is he [taking/take] the train? / I’m [leaving/leave] at three. / [Are/Do] you covering my shift?
Arrange a call across two time zones. Your partner can only meet after lunch. Offer two slots, then confirm one in both time zones.|Поменяйтесь ролями и перенесите встречу на другой день.|Are you free …? • Could we move …? • We’re meeting at …
Write a calendar invitation and a five-line update. Include both local times, the people and the next step.
###
vika|Ch14|A2|The Man on the Island
Jim is alone on the island. He hears someone in the trees. What would you like to know about this stranger?
shore:берег;goat:коза;sailor:моряк;hide:прятаться;trust:доверять;boat:лодка
Reader|Guide|I thought Jim was alone. Who is the man in the trees?|His name is Ben Gunn. He was a sailor.|How long has he been on the island?|Three years. He lives on what he can find.|Does he want money or food?|He talks about money, but he especially misses cheese.
Who was Ben?~A sailor~A cook~A doctor / What does he miss?~Cheese~Apples~Tea
A short retelling of Treasure Island, Chapter 15. Jim sees a strange figure moving quickly between the trees. The man is wearing old clothes made from pieces of cloth and animal skin. He tells Jim that other sailors left him on the island three years ago. // Ben says he is rich, but Jim cannot see any money. Then Ben shares a secret. He has made a small boat and hidden it under a white rock. Jim now has a reason to listen carefully.
What has Ben hidden?~A boat~His clothes~Cheese / What does Jim know only from Ben’s words?~Ben is rich~Ben wears old clothes~Ben moves quickly
For and since|For указывает длительность, since — начальную точку. Для ситуации, которая продолжается, используйте have или has + третья форма.|He has lived here for three years. Jim has known him since this morning.
Ben has lived here [for/since] three years. / Jim has been here [since/for] noon. / How long [has/have] he been alone? / They have [known/knew] him for an hour.
Interview Ben. Ask about food, time and the boat. Then tell Jim which part of the story you believe and which part you want to check.|Разделите факты и догадки. Придумайте вопрос, который Джим мог бы задать Бену.|How long have you …? • I believe … because … • I’m not sure about …
Write Ben’s diary entry in 60 words. Use for, since and one detail from the story. Mark one detail you invented.
###
sasha|4A|B1|The Four-Day Experiment
Masha can test a four-day week for a month. What should she measure besides hours?
trial:пробный период;day off:выходной;workload:нагрузка;deadline:срок;survey:опрос;turn down:отклонить
Masha|Dan|If we close on Fridays, who will answer customers?|We could take different days off. I’d rather work on Friday than on Monday.|Would you mind covering the phone on Fridays, then?|No, as long as someone covers my Monday meetings.|I can do that. Shall we ask the others before we promise anything?|Definitely. Last time we changed the timetable, nobody asked the part-time staff.
What does Dan prefer?~Friday work~Monday work~Weekend work / Who was left out last time?~Part-time staff~Customers~Managers
The trial finished on Monday. Everyone met their deadlines, and nine of twelve staff members wanted to continue. However, the average working day grew by forty minutes. The team answered fewer Friday calls because only one person knew the booking system. // Masha suggested training a second person. Her director offered to pay for training but refused to extend the trial until the team agreed on a limit for daily hours.
Which result suggests a heavier day?~Longer hours~More staff~Missed deadlines / What must happen before an extension?~Agree on a daily limit~Hire twelve people~Cancel training
Polite requests|После Would you mind используйте -ing. После Could you ставьте глагол без to. No, not at all означает согласие выполнить просьбу.|Would you mind calling back? Could you cover Friday?
Would you mind [working/to work] on Monday? / Could you [check/checking] the rota? / Would you mind if I [left/will leave] early? / Happy to help → [Not at all/I’m afraid I can’t].
Negotiate a rota. The manager needs daily cover. The employee wants Mondays off and cannot work late. Agree on a trial and a way to measure success.|Сформулируйте две вежливые просьбы и один отказ с альтернативой.|Would you mind …? • I’m afraid … • How about …?
Write an 80-word proposal with two requests, one limit on working hours and a measurable goal.
###
yulia-k|3A|B1|The Call I Nearly Missed
A listener on Pure Luck says a wrong number changed her life. Predict two possible endings.
caller:звонящий;audition:прослушивание;mix up:перепутать;overhear:случайно услышать;recognise:узнать;chance:возможность
Caller|Host|I was practising a song when a stranger rang and asked for a plumber.|Did you hang up straight away?|Almost. He had heard me singing before I realised my phone had answered automatically.|So did he offer you a job?|No, he gave me the number of a local choir. I nearly threw it away.|What finally made you call?
Who was the stranger looking for?~A plumber~A singer~A host / What did the caller receive?~A number~A contract~A ticket
By the time I rang the choir, the winter auditions had finished. I offered to help put out chairs instead. At the first rehearsal, the conductor recognised my voice. We had gone to school together, but we hadn’t spoken for twelve years. // She invited me to sing with the group in spring. The stranger never heard me perform. I still wish I had asked his name.
Why did she help with chairs?~Auditions were over~She disliked singing~Her friend refused to sing / Who was an old friend?~The conductor~The stranger~The plumber
Past Perfect|Более раннее из двух прошлых событий обозначьте had + третья форма. Основное событие расскажите в Past Simple.|When I called, the auditions had finished.
By the time I arrived, they had [left/leave]. / I recognised her because we [had met/have met] before. / She [called/calls] yesterday. / We hadn’t [spoken/spoke] for years.
Host a radio interview. The caller must reveal an earlier event only after the host asks a follow-up question. Retell the story in time order.|Используйте три вопроса и придумайте альтернативный финал.|By the time … • Had you ever …? • If only …
Send an 80–100 word story to Pure Luck. Include two earlier events, a surprising connection and one regret.
###
olya-b1|3A|B1|The Letter in the Lining
Masha finds a letter in her grandmother’s coat. Should she open it? What would change your mind?
lining:подкладка;envelope:конверт;handwriting:почерк;seal:печать;return address:обратный адрес;permission:разрешение
Masha|Uncle|I found this envelope while I was fixing the lining. Is that Grandma’s handwriting?|It looks like hers, but she usually wrote in blue. This is pencil.|The envelope says “For Vera”. Was that her sister?|It was her best friend. They stopped writing when Vera moved abroad.|Do you know where Vera lives now?|No, but I think her son still runs the bakery near the bridge.
What makes the uncle uncertain?~The pencil~The paper size~The address / Who was Vera?~A friend~A sister~A neighbour’s daughter
At the bakery, Vera’s son explained that his mother had returned two years earlier. He asked Masha not to open the envelope. That evening Vera called and invited her over. // Inside was a map of the town as the two friends remembered it. Vera said that they had drawn it together. The writing was hers. She asked whether Masha could add the new bakery to the map.
Who wrote on the map?~Vera~Grandmother~Masha / What did Vera want to add?~A bakery~A bridge~A school
Reported questions|В косвенном вопросе используйте порядок слов утверждения. Для общего вопроса добавьте if или whether. После asked в рассказе о прошлом время часто сдвигается назад.|Where does she live? → He asked where she lived.
He asked where she [lived/did she live]. / She wondered [whether/did] I could help. / He asked who [had written/had wrote] it. / She asked me [not to open/don’t open] it.
Interview Vera about three places on the map. Then report her questions to a family member without using direct speech.|Сначала задайте вопросы, затем перескажите ответы и встречные вопросы.|She wanted to know … • He asked whether … • I explained that …
Write a 90-word family newsletter. Include two reported questions and one polite request.
###
sasha-b1|4A|B1|Thirty Days Without Takeaways
A chef promised to cook at home for a month. What would count as success if she missed two days?
takeaway:еда навынос;leftovers:остатки еды;stick to:придерживаться;cut down on:сократить;receipt:чек;batch:партия
Chef|Reporter|I’ve been cooking at home for three weeks, and my freezer is full.|How many meals have you made so far?|Twenty dinners. I bought one takeaway after a late shift.|Have you been keeping the receipts?|Yes. I thought I was saving money, but I’ve spent more on ingredients than usual.|So what have you actually gained?
How many dinners has she cooked?~Twenty~Twenty-one~Thirty / What surprised her?~The cost~The late shift~An empty freezer
The receipts show £90 in spending compared with £80 last month. However, the chef has frozen ten extra portions. She has also been sharing leftovers with a neighbour who works nights. // The reporter’s first headline was “Cooking costs more”. After seeing the freezer, he changed it to “What does a dinner really cost?” The chef wants to repeat the experiment until all the frozen portions are gone.
Why is the first headline too simple?~Some food is for later~No receipts exist~She ate out every day / Who gets some leftovers?~A neighbour~The reporter~A manager
Present Perfect Simple and Continuous|Для количества и результата используйте have + третья форма. Для деятельности на протяжении периода — have been + форма на -ing.|I’ve made ten meals. I’ve been cooking all day.
How many meals have you [made/make] so far? / She has been [saving/save] receipts. / He has [changed/change] the headline. / We’ve been cooking [since/for] noon.
Interview the chef. Ask two questions about effort and two about results. Agree on a fair headline and defend it.|Сравните затраты и результат. Уточните, каких данных пока не хватает.|How long have you been …? • How many have you …? • So far …
Write a 90-word progress report about a challenge. Give two numbers, a difficulty and a next step.
###
ekaterina|4A|B1|A Job That Doesn’t Exist Yet
Imagine a city where every street needs more shade. Who could design a new job to solve this problem?
vacancy:вакансия;applicant:кандидат;shade:тень;resident:житель;requirement:требование;apply:подать заявку
Interviewer|Applicant|Our city needs someone who can find the hottest walking routes. What would you do first?|I’d speak to residents who walk to work and mark the places where they stop to rest.|Do you have a tool that could help?|Yes, a map which shows the temperature at different times.|Some streets are busy only in the evening. Would you visit them then?|I could do two evenings a week, but I’d need to know the dates in advance.
Who would the applicant consult?~People who walk to work~Only drivers~Tourists on buses / What does he need in advance?~Dates~A new map~An office
The city can hire one person for six weeks. A local school has offered volunteers who can collect temperatures at noon. A shop owner whose windows face the square has offered space for a public map. // The first report must recommend a route where older residents can walk comfortably. The budget covers temporary seats, but planting trees will have to wait until autumn.
Who offers space for a map?~A shop owner~The school~A driver / What can be funded now?~Seats~Trees~A second job
Defining relative clauses|Who описывает человека, which — вещь, where — место действия, whose — принадлежность.|A resident who walks. A street where people rest. A shop whose windows face south.
Find someone [who/which] listens. / A tool [which/where] measures heat. / A place [where/whose] we can rest. / A resident [whose/who] home is nearby.
Design a vacancy for an unusual local job. Interview a candidate who lacks one requirement. Decide whether another skill makes up for it.|Опишите обязанности и объясните решение после интервью.|We need someone who … • This is a role where … • I’d hire … because …
Write an 80–100 word vacancy. Include a person, a tool, a place and one unusual requirement using relative clauses.
###
iola|4D|B1|The Refill Test
A school has stopped selling plastic bottles. What change would make the experiment fair to everyone?
refill:наполнять снова;tap:кран;queue:очередь;survey:опрос;waste:отходы;spare:запасной
Student|Caretaker|The new tap has been used hundreds of times, but the queue is getting longer.|A second tap was ordered last week. It hasn’t been delivered yet.|Could spare bottles be kept in the office? Some students forget theirs.|They could, but someone would have to wash them every day.|Our eco club can help on Tuesdays and Thursdays.|Then we still need a plan for the other three days.
What has been ordered?~A second tap~A hundred bottles~A dishwasher / What is unresolved?~Daily washing~The tap colour~The price of drinks
In the first week, 240 disposable bottles were collected. In the second week only 150 were found. The school celebrated a drop of 90. // A student pointed out that two classes had been away on a trip during week two. The eco club decided to count waste per student next time. A short survey will also be sent to families who use the refill station.
Why is the comparison uncertain?~Attendance changed~The tap broke~The bins disappeared / What will be measured next?~Waste per student~Trip length~Bottle colour
Passive voice|Когда важнее действие, чем исполнитель, используйте be в нужном времени и третью форму глагола.|A tap was ordered. Bottles are washed. A survey will be sent.
Bottles [are/is] washed daily. / The tap was [ordered/order] yesterday. / A survey will [be sent/send] tomorrow. / Two bins have been [added/add].
Run a school meeting. One person wants a full ban. Another wants a trial. Agree on a fair test, a cleaning rota and two measurements.|Объясните, как будет оцениваться результат, и сформулируйте условие продолжения эксперимента.|It was suggested that … • Unless … • The results will be …
Write a 90-word report. Separate observed facts from possible explanations and describe next week’s test.
###
milana|4A|B1|The Museum of Failed Ideas
Which failed invention deserves a place in a museum? What could visitors learn from it?
prototype:прототип;leak:протекать;handle:ручка;display:экспозиция;improve:улучшить;drawback:недостаток
Guide|Visitor|This umbrella was designed to collect rainwater in its handle.|Why would anyone carry the extra weight?|The inventor wanted to water plants on the way home.|Did it work?|It collected water beautifully. Unfortunately, it leaked whenever the owner sat down.|So the real problem wasn’t collecting the water. It was keeping it there.
What was the water for?~Plants~Drinking~Cleaning shoes / When did it leak?~When the owner sat down~Only at night~Before it rained
The first prototype was made from wood. A lighter model was tested by six volunteers, who all used the same bus route. Five reported wet seats. The sixth walked home because the bus was full. // A visitor suggested a removable container. The museum has invited students to draw a new version, but the original must remain unchanged.
Why did the sixth tester avoid a wet bus seat?~He walked~The handle was empty~He repaired it / What must stay unchanged?~The original~The bus route~The drawings
Purpose and function|To + глагол объясняет цель действия. For + форма на -ing описывает назначение предмета.|I opened it to collect water. It’s a tool for collecting water.
I came to the museum [to see/for see] the model. / A handle for [carrying/carry] water. / We tested it [to find/for find] leaks. / This part is for [holding/hold] the bottle.
Pitch a redesign to the museum guide. You may change one part only. Your partner must find a drawback and ask for a demonstration.|Объясните назначение детали и сравните две версии.|It’s designed to … • It’s useful for … • The main drawback is …
Write a museum label in 80 words. Explain the object’s purpose, its failure and one improvement.
###
marina|4A|B1|The Photograph We Couldn’t Place
An old photo shows a snowy dacha, but the date on the back says July. Suggest two explanations.
faded:выцветший;caption:подпись;background:задний план;print:отпечаток;notice:заметить;belong to:принадлежать
Olga|Brother|I found a snowy photo with July written on the back. Do you remember that winter?|We used to spend summers there, but I don’t remember a winter visit.|Look at the background. The old apple tree is still there.|Grandpa cut it down before we started school. Who wrote the date?|Mum says she only wrote dates when she collected the prints.|Then July might be the month she picked them up.
What used to grow there?~An apple tree~A pear tree~A rose bush / What might July refer to?~Collecting the prints~Planting a tree~Starting school
When Olga called her aunt, she discovered that the family had lent the dacha to neighbours one January. They had taken a photograph of their dog in the snow and left the camera behind. // Olga’s mother finished the film in summer. By the time she collected the prints, the neighbours had moved away. Olga found their old address, but the envelope came back unopened.
Who took the winter photo?~The neighbours~Olga~Her mother / What happened to the letter?~It came back~It reached the dog’s owner~It was never sent
Narrative tenses|Past Simple ведёт рассказ. Past Continuous даёт фон, Past Perfect показывает, что случилось раньше.|While I was looking, I found a photo someone had hidden.
While I [was searching/am searching], the phone rang. / She had [taken/took] the picture earlier. / We [found/find] it yesterday. / By July they had already [moved/move] away.
Tell the story from the neighbour’s point of view. Your partner interrupts twice to check the sequence. Then invent a way to return the print.|Включите фоновое действие, более раннее событие и неожиданную развязку.|While I was … • By the time … • It turned out …
Write a 90-word story about a photo. Reveal the real date only in the final sentence.
###
ksenia|4D|B1|Two Witnesses, One Suitcase
Two people describe the same suitcase. One says green, the other blue. Can both be honest?
witness:свидетель;suitcase:чемодан;label:ярлык;platform:перрон;belongings:вещи;claim:заявлять
Clerk|Witness|You said the passenger left a blue suitcase. Where were you standing?|Behind the café window. I could see the handle clearly.|Another witness told me it was green. Did you see a label?|Yes, a white triangle. The glass in the café is blue, by the way.|That might explain the colour. Did you see who took it?|No. Someone blocked my view just as the train arrived.
Where was the witness?~Inside the café~On the train~Near the ticket desk / What did he see clearly?~The handle~The owner’s face~A name
The second witness said she had seen a green case with a white triangle. She remembered a child tying a yellow ribbon to it. A traveller later claimed the case and described the ribbon before the clerk mentioned it. // The clerk asked the traveller to describe the contents. She named three books in Spanish, but the case contained only clothes. The clerk decided to wait for more evidence.
Which detail did both witnesses mention?~A white triangle~A yellow ribbon~Three books / Why did the clerk wait?~The contents did not match~The café closed~The train left
Reported statements|Say не требует указания собеседника. После tell нужен адресат. Передавая прошлое событие, можно сдвинуть Past Simple в Past Perfect.|He said it was blue. She told me she had seen a ribbon.
He [said/told] it was green. / She [told/said] me the truth. / They said they had [seen/saw] it. / The clerk told [us/we] to wait.
One person is a witness, the other a clerk. Add two details, then report the account to a colleague. Separate what was seen from what was inferred.|Предложите ещё одну проверку, не раскрывая содержимое чемодана.|She told me … • He said … • It might have been …
Write a 100-word incident note with two reported statements, a contradiction and a question that remains open.
###
alina-2|1C|B1|When the Plan Changes
You planned an outdoor training session for twelve children. It starts raining and the only available room is tiny. What do you change first?
backup plan:запасной план;split into:разделить на;equipment:инвентарь;take part:участвовать;run out of:исчерпать;in advance:заранее
Mia|Dan|We’ve got twenty minutes before the group arrives. If the rain continues, we’ll have to move indoors.|The small room is free, but there’s only space for six children to move at a time.|What if we split them into two groups? One group can design a game while the other tries it.|That could work, as long as everyone gets a turn. What will we do if we run out of time?|We’ll change groups after eight minutes, even if the game isn’t finished.|Then I’ll prepare instruction cards. Could you let the parents know about the change?
What limits the session?~Space~The number of coaches~A lack of paper / What will Dan prepare?~Cards~A message to parents~A scoreboard
Last week the first group spent six minutes discussing the rules and only two minutes testing them. The second group copied the first team’s idea because they felt rushed. One child asked why drawing a game counted as training. // This week Mia will give each group a sample game and ask them to change just one rule. If they finish early, they can explain the change to a partner. Nobody has to speak in front of the whole class.
Why did the second team copy the first?~They felt rushed~They lost the cards~The coach required it / What is optional?~Speaking to the whole class~Changing groups~Changing one rule
First conditional and time clauses|Реальный будущий результат выражаем will + глагол. После if, unless и as soon as в условии или придаточном времени ставим Present Simple. Unless значит «если не».|If it rains, we’ll go inside. We’ll start as soon as everyone arrives.
If the room [is/will be] free, we’ll use it. / We’ll switch as soon as the timer [rings/will ring]. / Unless we [hurry/will hurry], we’ll be late. / If they finish early, they [will help/helped] us. / We won’t start until everyone [arrives/will arrive].
Plan a twenty-minute session with two eight-minute rounds. Explain how you will use the remaining four minutes. Your partner is a parent who thinks one group will miss out.|Ответьте на возражение родителя. В середине разговора узнаёте, что пришли ещё двое детей. Измените план, сохранив лимит в шесть активных участников.|If …, we’ll … • Unless … • Everyone will get a turn because …
Write a 100–120 word message to parents. Describe the change, give two conditions and explain how you will include everyone. Reuse mustn’t and don’t have to.
###
zakhar-mikhail|5C|B2|The Memory Auction
Two witnesses remember a film scene differently. You have ten points to spend on their claims. Would you pay more for confidence or detail?
reliable:надёжный;footage:видеозапись;prompt:подсказка;contradict:противоречить;recall:вспоминать;back up:подтверждать
Editor|Producer|I’ve got two accounts of the festival final. Both viewers insist they remember the ending perfectly.|Let me guess. One of them claims the winner walked off before the applause.|Exactly. But she watched a shortened clip that cut straight to an empty stage.|And the other viewer?|He remembers a standing ovation. Apparently he was listening to the audio stream while driving home.|So neither of them actually saw the whole ending. Do we have the original footage?|Only the first forty seconds. The camera operator switched to the audience just before the result.|Then I’d be wary of publishing either claim as a fact.
What limits the first account?~An edit~Poor sound~A late arrival / What could the second viewer verify directly?~The sound of applause~Whether people stood~An empty stage
The festival later released a continuous audio recording. At 00:41 the host announces the result. At 00:46 applause begins. At 00:52 someone says, “She’s gone.” A photograph taken at 00:55 shows the winner at the edge of the stage, holding a microphone. // The photographer confirms the picture was taken during the final, but his camera clock was never synchronised with the recorder. The host later explains that he was talking about his assistant. The editor has to decide whether to correct an earlier headline claiming the winner had stormed out.
Why is the exact sequence uncertain?~The clocks may disagree~The photo is missing~The host was absent / Who did the host say had gone?~His assistant~The photographer~The winner
Hedging and degrees of certainty|Use appears to have + past participle for a cautious inference about the past. Distinguish evidence that suggests a claim from evidence that proves it. A modal perfect can leave alternatives open.|The clip appears to have been edited. The clocks may have differed.
The video appears [to have been/to being] shortened. / The witness may have [misheard/mishear] the remark. / There is little evidence [that/what] she left early. / The clocks are unlikely [to have matched/matching] exactly. / The picture seems [to show/showing] a microphone.
A is the editor. B is the fact-checker. Bid up to ten points in total on three claims: the crowd stood, applause followed the result, the winner left angrily. Defend every bid. Swap sides and challenge the most expensive claim.|Agree on a headline of twelve words or fewer. Identify one piece of evidence that would change your minds. Reuse persuade or make from the previous lesson.|The evidence suggests … • That doesn’t rule out … • We can safely say …
Write a 140–170 word correction. Distinguish two verified facts from two inferences. Address the strongest objection and give a more defensible headline.
###
dmitry|4B|B2|The Cost of Being Right
The online shop is back up. Two managers disagree about the next release. What evidence would justify a delay?
trade-off:компромисс;rollback:откат;estimate:оценка;overlook:упускать;contingency:резервный план;outcome:результат
Product lead|Engineer|The post-mortem says a smaller launch would have limited the disruption. Can we release to ten per cent of customers today?|We could, provided we agree in advance what would make us stop.|Last time we waited for a hundred complaints. What would you use instead?|The proportion of failed orders. We’d have spotted the problem earlier if we’d tracked that by region.|Wouldn’t a small sample make the figures unreliable?|It might. That’s why I’d combine a minimum order count with a time limit.|Give me an example I can explain to the board.|Let’s compare the first two hundred orders with a similar group on the old version.
Why reject raw complaints?~They can arrive too late~They are always false~The board forbids them / What is the proposed comparison?~Two similar groups~Two unrelated products~Two managers
The pilot processed 200 orders and eight failed. In the comparison group, four of 200 failed. Six of the eight pilot failures came from one region where a delivery partner had suspended service. No orders in the comparison group came from that region. // The release manager wrote that the new version had doubled the failure rate. The analyst accepted the arithmetic but disputed the explanation. A matched comparison would take another day, and the marketing slot would be lost.
What was the pilot failure rate?~4%~8%~2% / Which issue weakens the causal claim?~Different regional coverage~Equal sample sizes~A missing total
Mixed conditionals|Past cause and present result: if + past perfect, would + verb. Present constraint and past result: if + past simple, would have + past participle.|If we’d planned better, we’d have a fallback now. If the sample were representative, we would have trusted yesterday’s report.
If we had checked earlier, we [would know/would have known] the answer now. / If our tools were better, we [would have noticed/will notice] it yesterday. / Had we [matched/match] the groups, the result would be clearer now. / If the outage hadn’t happened, we [would be/will be] live now.
Hold a release review. One side must protect the marketing slot, the other must justify a delay. Quantify both risks and agree on a decision that can be reversed.|Challenge a causal claim. State a measurable condition that would make you reverse the decision, then give a thirty-second board update.|Had we … • If we were … • What would change my mind is …
Write a 150-word decision memo. Include the two rates, a limitation, a counterfactual and a concrete next step with an owner.
###
alexey-b2|3A|B2|Who Owns the Copy?
A museum discovers that its most popular portrait is a copy. Should it stay on display if visitors still love it?
attribution:авторство;provenance:история владения;workshop:мастерская;disclose:раскрывать;replica:копия;misleading:вводящий в заблуждение
Curator|Collector|You’ve asked us to remove the portrait, even though we’ve corrected the label. Why?|The catalogue still describes it as an original. People book before they see your label.|Would you accept a digital correction while we wait for the next print run?|Only if ticket holders are told before they travel. The old attribution was the main selling point.|We can do that. But the workshop copy has a remarkable history of its own.|I agree. What I object to is the gap between what you sell and what visitors actually see.
Where is the outdated claim?~The catalogue~The new label~A private letter / What does the collector want first?~Advance notice~A new frame~A higher price
A receipt dated 1890 describes a portrait “after the master”. A later inventory drops the word “after”. The first owner’s granddaughter recalled that the family had always called it “the original”, although she had never seen the receipt. // The museum’s conservator found that the canvas was produced decades after the artist died. The painting was nevertheless made in a workshop that continued his techniques. The trustees now have room for a label of only forty words.
Which evidence most strongly challenges the attribution?~The canvas date~Family tradition~Label length / What changed in the inventory?~A qualifying word vanished~The price doubled~The artist signed it
Concession and contrast|Although introduces a clause. Despite takes a noun or an -ing form. Use even if for a hypothetical concession and even though for an accepted fact.|Despite being a copy, it attracts crowds. Even if the label changes, some visitors may complain.
[Although/Despite] the label was corrected, the advert remained. / Despite [being/be] popular, it was removed. / [Even if/Despite] we find another receipt tomorrow, doubts may remain. / In spite [of/for] the evidence, he disagreed.
Negotiate a forty-word museum label. A curator wants to retain public interest. A collector wants full disclosure. Decide which facts deserve space and which belong online.|Read the label aloud. Your partner identifies one misleading implication. Revise it without adding words.|Although … • Despite … • Even if … • We can acknowledge … without …
Write a 150-word response to a disappointed visitor. Concede a valid concern, distinguish evidence from tradition and offer a remedy.
###
pasha|4D|B2|The Rescue Interview
Two documentary makers offer to tell a sailor’s story. One promises a dramatic ending, the other offers editorial control. Which matters more?
account:версия событий;turning point:поворотный момент;portray:изображать;omit:опускать;reluctant:неохотный;insist on:настаивать на
Producer|Sailor|Our trailer says you never considered giving up. That’s what makes the ending so powerful.|Actually, I considered it every morning. I’m reluctant to let that line stand.|Could we say that you refused to give up instead?|That’s closer, but you’ve left out the radio operator. She kept asking me simple questions so I could focus.|We only have thirty seconds. Would you accept a credit at the end?|I’d rather you cut the shot of me waving and use her voice, provided she agrees.
What is inaccurate about the trailer?~It denies his doubts~It names the wrong boat~It changes the date / What does he want to replace?~A shot of himself~The interview~The final credit
The operator agreed to be quoted but declined to have her voice broadcast. A reporter proposed asking an actor to read her words. The sailor initially welcomed the idea, then discovered that the script combined remarks from three different days into a single exchange. // The producer argued that compressing time made the sequence easier to follow. The reporter suggested adding dates on screen. That would leave only eight seconds for the ending.
What did the operator refuse?~Use of her recorded voice~Any quotation~An on-screen date / Why is the script disputed?~It merges different days~It is silent~It omits all questions
Reporting verb patterns|Admit and suggest take -ing. Refuse and agree take to + verb. Insist on takes -ing. Remind needs a person before to + verb.|He admitted doubting himself. She refused to appear. They insisted on checking the dates.
He admitted [feeling/to feel] afraid. / She declined [to speak/speaking] on camera. / They insisted on [adding/add] dates. / He reminded us [to ask/asking] first. / She suggested [using/to use] captions.
Negotiate a thirty-second trailer. Protect the operator’s wishes, preserve the timeline and leave room for an ending. Perform it, then report three decisions using different verbs.|Your partner challenges one omission. Explain the trade-off and revise one line.|We agreed to … • She declined to … • They insisted on …
Write a 140-word production note. Report four decisions, explain a compromise and say what you wish the first editor had done differently.
###
darya|2A|B2|The Quietest Voice
A pupil rarely speaks in class but produces thoughtful written work. What would count as real progress in speaking?
participation:участие;rehearse:репетировать;prompt:подсказка;peer:сверстник;barrier:препятствие;take the floor:взять слово
Teacher|Mentor|I’ve been praising every contribution, but the quieter pupils seem to speak even less now.|What happens immediately after a child answers?|I repeat the answer, correct any mistakes and ask the class to applaud.|Have you asked how that feels? Being singled out might be part of the problem.|One girl said she’d rather rehearse with a partner before speaking publicly.|Then why not compare two routines? Keep the question the same and change who hears the first answer.
What may discourage pupils?~Public attention~Written work~Short questions / What should stay constant?~The question~The audience~The applause
During Monday’s discussion, five pupils spoke to the whole class. On Wednesday, everyone rehearsed in pairs first and nine pupils volunteered. The teacher concluded that rehearsal had solved the problem. // A colleague pointed out that Wednesday’s topic was familiar and two confident speakers were away. In anonymous notes, some pupils asked for more thinking time. One wrote, “I spoke twice in my pair, but you only counted the second part.” The teachers decided to measure participation in more than one way.
What else changed on Wednesday?~The topic and attendance~The teacher’s name~Class length / What did the count overlook?~Pair contributions~Public answers~Absent teachers
Cleft sentences for emphasis|Use What … is … to foreground a need or finding. Use It was … that … to highlight a particular detail. Keep the original meaning and tense.|What pupils need is thinking time. It was the public applause that worried her.
What worries me [is/does] the silence. / It was the audience [that/what] changed. / What she asked for [was/were being] a pause. / [What/That] we overlooked was pair work.
Run a mentoring conversation. A teacher wants a participation score. A mentor challenges the measure. Agree on a two-lesson trial with one constant and two indicators.|Give feedback without blaming the teacher. Emphasise the key change with two different cleft sentences.|What I noticed was … • It was … that … • You might want to …
Write a 150-word observation report. Separate evidence from interpretation, use two emphatic structures and propose a fair comparison.
"""
