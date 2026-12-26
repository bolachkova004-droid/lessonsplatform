"""Марина 4B «The Parcel on the Doorstep» (modals of deduction) · Юля 3B «The Box Behind the School» (remember / forget / stop / try).
Структура урока та же, что в l_zz_follow.py."""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location('follow_base_myo', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l_zz_follow.py'))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

# focus|gist|gap1|gap2|sentence to build|3 questions|card A|card B|twist|cue|reply
base.TASKS = {row[0]: row[1:] for row in (line.split('|') for line in """marina|Противоположность must в выводах — can’t, а не mustn’t. Mustn’t означает запрет.|Whose present do they think it could be?|She [must] be at home: I can hear her radio.~sure: yes|He [can’t] be hungry. He has just had lunch.~sure: no|It might be a present|How well do you know your neighbours?|Would you open a parcel with no name on it?|What can a person’s bag tell you about them?|You found a small key with a red ribbon on the stairs. Say what might be true and ask for more clues.|You know that the ribbon is new and the woman in flat five has just bought a bike. Help your partner to decide.|The woman in flat five says the key isn’t hers. Change your deduction.|Whose could it be?|It might be our neighbour’s.
yulia-k|Сначала спроси: это уже случилось или это ещё надо сделать? Было — форма на -ing. Надо сделать — to + глагол.|Why hasn’t anybody opened the box?|I remember [meeting] her at a party years ago.~meet|Don’t forget [to call] your mum tonight.~call|I remember promising to open it|What would you put in a time capsule?|What do you clearly remember doing as a child?|Is there something you meant to do and never did?|You want to open the capsule tonight. Explain what you remember putting inside.|You want to wait until everyone can come. Remind your partner what you all promised.|One friend can only join online tonight. Find a new plan.|Do you remember doing that?|No, but I remember promising to come back.""".splitlines())}
base.CONTEXT = {row[0]: row[1:] for row in (line.split('|') for line in """marina|A _ is waiting for you at the post office.|Read the _ on the box before you open it.|There is no name, so we don’t know the _.|The old ticket was our only _.|Don’t _ that he is angry. Ask him.|Can you help me to _ this present?
yulia-k|We put our letters in a time _.|The old photos are in the _ under the roof.|You made a _, so you should keep it.|I don’t _ anything I said.|I _ all my old tickets in a tin.|Don’t _ now. You are nearly there.""".splitlines())}

UNITS = """
marina|4B|B1|The Parcel on the Doorstep
Last time an old photo kept a secret. Today a parcel arrives with no name on it. Would you open it?
parcel:посылка;label:этикетка;sender:отправитель;clue:подсказка, улика;assume:предполагать;wrap:заворачивать
Nina|Oleg|There’s a parcel on our doorstep with no name on it.|It can’t be ours. We haven’t ordered anything.|It might be a present. It’s wrapped in newspaper.|Look at the date. That newspaper is from last week.|The sender must live nearby. It’s our local paper.|Could it be from Mrs Petrova upstairs? She wraps everything like that.|She can’t have left it today. She’s been at her daughter’s since Monday.|Then someone might be looking after her flat.|Let’s ask before we open it.
What is the parcel wrapped in?~Newspaper~Gold paper~A plastic bag / Why is the newspaper a clue?~It is the local paper~It has their name on it~It is in English / Where is Mrs Petrova?~At her daughter’s~At home~At work / What do they decide to do?~Ask first~Open it now~Throw it away
Nina knocked on three doors. A student on the first floor had seen an old man with the parcel at about nine. He was wearing slippers, so she thought he must live in the building. // The man was Anton from flat two. He said the parcel wasn’t from him. He had only carried it upstairs because the postman had left it by the lift. // Inside there was a jar of jam and a card without a signature. The card thanked the neighbours for feeding a cat. Nina and Oleg had never fed one, but the family who lived in their flat before them had.
Why did the student think the man lived there?~He was wearing slippers~He had a key~He knew her name / What had Anton done?~Carried the parcel upstairs~Made the jam~Written the card / Who was the present probably for?~The family who lived there before~Nina and Oleg~Anton
Modals of deduction|Когда мы не знаем точно и делаем вывод: must — почти уверены, что да; might или could — возможно; can’t — почти уверены, что нет. После них глагол без to. О прошлом: must have + третья форма.|He must be at home: the light is on. She might have left early.
She [might be/might to be] at work. / He [must have/must has] forgotten his key. / They can’t have [seen/saw] us. / The light is on, so they [must/can’t] be at home. / It [can’t/must] be ours. We didn’t order anything. / I’m not sure. It [might/must] be a present.
A bag was left on a bus with a child’s glove, a train ticket and a wet umbrella in it. Decide what must, might and can’t be true about the owner.|Каждый вывод подкрепите уликой: because…|It must be … because … • It might be … • It can’t be …, because …
Write 80–100 words about a small mystery at home or at work. Use must, might, can’t and three new words.
###
yulia-k|3B|B1|The Box Behind the School
Last time one call nearly passed you by. Now think about a promise you made years ago. Did you keep it?
capsule:капсула;attic:чердак;promise:обещание;regret:жалеть;keep:хранить;give up:сдаваться, бросать
Lena|Max|Do you remember burying a box behind the school?|I remember promising to open it after ten years. I don’t remember burying it.|You forgot to bring a photo, so you drew yourself instead.|Did I? I hope you stopped me putting in my maths test.|I tried to stop you, but you were very proud of it.|The ten years ended in May. Why did nobody call?|Katya meant to, but she moved and lost the list.|Let’s try writing to the school. Someone may know where it is.|Good idea. And this time I’ll remember to bring a camera.
What did Max promise to do?~Open the box later~Bury a photo~Call Katya / What did he do instead of bringing a photo?~Drew himself~Wrote a poem~Brought a camera / Why didn’t Katya call?~She moved and lost the list~She forgot the date~She didn’t want to / What will they try first?~Writing to the school~Digging at night~Calling a newspaper
The school had built a new gym where an oak tree used to be. The caretaker remembered moving a metal box before the work began. He had stopped to read the label and seen the words Please do not open yet. // He tried to put it in the office, but there was no space. In the end he took it to the attic above the library and forgot to write this down. // When Lena and Max opened the box, they found an envelope for a teacher who had since given up teaching. They regretted opening the box without her and decided to take her the letter.
What did the caretaker remember?~Moving the box~Opening the envelope~Planting a tree / What did he forget to do?~Write down where he put it~Close the attic~Call the teacher / What will Lena and Max do with the letter?~Take it to the teacher~Read it aloud~Put it back
Remember · forget · stop · try|С to речь о деле, которое надо сделать: remember to call — не забыть позвонить. С -ing — о том, что уже было: remember calling — помнить, как звонил. Stop talking — перестать говорить, stop to talk — остановиться, чтобы поговорить. Try to — стараться, try -ing — попробовать как способ.|Remember to lock the door. I remember locking it.
We decided [to open/opening] the box. / He gave up [teaching/to teach] last year. / I regret [not calling/not to call] her sooner. / Please remember [to bring/bringing] a camera tomorrow. / I clearly remember [burying/to bury] it: it was raining. / We were walking when she stopped [to read/reading] a notice on the wall.
Plan a time capsule for your town. Choose three objects and write one promise for the people who will open it.|Объясните выбор и расскажите об одном случае из прошлого с remember + -ing.|I remember …-ing • Don’t forget to … • Have you tried …-ing?
Write 80–100 words to yourself in ten years. Use remember and stop with both forms and three new words.
"""


def build():
    return [base.build_one(block, 'n2') for block in UNITS.strip().split('\n###\n')]
