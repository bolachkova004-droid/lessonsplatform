"""Пелагея 3C «New Year Plans» (be going to, после 3A comparatives и 3B superlatives) ·
Захар и Михаил 6A «Eleven Minutes of Silence» (inversion for emphasis, после 5D past modals).
Структура урока та же, что в l_zz_follow.py."""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location('follow_base_pz', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l_zz_follow.py'))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

# focus|gist|gap1|gap2|sentence to build|3 questions|card A|card B|twist|cue|reply
base.TASKS = {row[0]: row[1:] for row in (line.split('|') for line in """pelageya|Три части: am / is / are + going to + глагол. Не пропускай am: I am going to cook.|Who is Tom going to visit?|She [is] going to cook.~be|We are going to [watch] a film.~watch|Are you going to cook|What are you going to do at New Year?|What are you going to cook?|Who are you going to call?|Ask about your partner’s plans. Where? What? Who?|You are going to visit your friend. You are going to take a bus and make a salad. You are not going to sleep early.|There are no buses. Change your plan. How are you going to get there?|What are you going to do?|I’m going to visit my grandma.
zakhar-mikhail|Only later we realised — ошибка. Нужно Only later did we realise. После Only when инверсия стоит в главной части: Only when it broke did we notice.|Is this sabotage or an oversight?|Never [have] I seen such a mess.~have|Not only did it [fail], it also deleted the file.~fail|Only later did we check the backup|Should a report ever name a junior employee?|When is a mistake the fault of the system?|Does hindsight make us unfair judges?|You are the director. Viewers demand a name. Argue for naming the cleaner, but find out what training was given.|You represent the staff. The cleaner received no instructions and the cable had no label. Propose an alternative.|A manager had been warned about the cable a month earlier. Revise your statement.|Who was responsible?|At no point was the cleaner told what the cable was for.""".splitlines())}
base.CONTEXT = {row[0]: row[1:] for row in (line.split('|') for line in """pelageya|I have got a _ for Saturday.|I am going to _ my grandma.|We are going to _ at home.|Dad is going to _ dinner.|The _ is at nine.|Look! The _ are beautiful.
zakhar-mikhail|The _ lasted eleven minutes.|Luckily, we had a _ on another drive.|It’s unfair to put all the _ on one person.|The mistake was an _, not a deliberate act.|With _, the warning signs were obvious.|Someone must be _ for checking the cables.""".splitlines())}

UNITS = """
pelageya|3C|A1|New Year Plans
It is almost New Year. Tom has got a plan. What are you going to do?
plan:план;visit:навещать;stay:оставаться;cook:готовить;train:поезд;fireworks:фейерверк
Anna|Tom|Hi Tom! What are you going to do at New Year?|I’m going to visit my grandma.|Are you going to go by car?|No, I’m not. I’m going to take the train.|What is your grandma going to cook?|She’s going to make a big cake.|Are you going to watch the fireworks?|Yes, we are. What about you?|I’m going to stay at home with my cat.
Who is Tom going to visit?~His grandma~His teacher~Anna / How is he going to travel?~By train~By car~By plane / What is grandma going to make?~A cake~A salad~Soup / Where is Anna going to stay?~At home~At a hotel~At school
Kate has got a plan for the holiday. On 31 December she is going to cook dinner with her dad. They are going to make a salad and a cake. // At night they are going to watch the fireworks. Kate’s little brother is not going to watch them. He is going to sleep. // On 1 January Kate isn’t going to get up early. In the afternoon she is going to visit her friend.
Who is Kate going to cook with?~Her dad~Her mum~Her brother / What is her brother going to do at night?~Sleep~Cook~Dance / When is she going to visit her friend?~On 1 January~On 31 December~On Monday
be going to • plans|Так говорим о планах. Сначала am, is или are, потом going to и глагол без окончаний. В вопросе am, is, are встаёт перед тем, кто делает: Are you going to cook?|I am going to cook. → I’m not going to cook. → Are you going to cook?
I [am/is] going to cook. / She [is/are] going to visit her friend. / They are going to [watch/watching] the fireworks. / [Are/Do] you going to take the train? / He [isn’t/don’t] going to sleep. / What [are you/you are] going to do?
Make a holiday plan together. Where are you going to go? What are you going to cook? What are you going to do at night?|Спроси учителя о планах. Потом расскажи о своих.|I’m going to … • Are you going to …? • What are you going to cook?
Напиши 5 предложений о своих планах на праздник: 4 с I’m going to и 1 с I’m not going to.
###
zakhar-mikhail|6A|B2|Eleven Minutes of Silence
Last time you put a ranking on trial. Now a live show has gone black. When did you last notice a weak rule only after it had failed?
outage:сбой, отключение;backup:резервная копия;blame:вина;oversight:недосмотр;hindsight:взгляд задним числом;accountable:ответственный
Kim|Ravi|Not only did the stream fail, we also lost the recording.|Had anyone checked the backup before we went on air?|Sam says he did. Only later did he realise he had tested yesterday’s file.|So it was an oversight, not sabotage.|Perhaps. But at no point was he asked to test it twice.|Are you saying the procedure is to blame?|Partly. Rarely do we notice a weak rule until it breaks.|In hindsight, yes. Still, somebody has to be accountable for the new one.|Then write it, and let’s both sign it.|Agreed, provided the whole team can challenge it first.
What was lost besides the stream?~The recording~The microphones~The guest list / What had Sam tested?~Yesterday’s file~The wrong microphone~Nothing / What does Kim partly blame?~The procedure~The weather~The audience / What does Ravi want before the rule is final?~The team can challenge it~Sam resigns~The show is cancelled
The outage lasted eleven minutes. About 4,000 people had been watching when the screen went black, and only 900 came back. The station’s first statement blamed a power cut. // An engineer later showed that the building had not lost power at all. A cleaner had unplugged one cable because nobody had told her what it was for. It had no label, and the backup ran through the same socket. // The director now wants to name the cleaner in the report. The union argues that this would punish the person with the least information. A third proposal describes the chain of events, names nobody and makes one manager responsible for the fix.
What did the first statement get wrong?~The cause~The length~The day / Why did the backup fail too?~It used the same socket~It had never been bought~The engineer deleted it / What does the third proposal do?~Assigns the fix without naming a culprit~Names the cleaner~Blames the union
Inversion for emphasis|После отрицательного или ограничивающего выражения в начале (never, rarely, not only, at no point, only later) вспомогательный глагол встаёт перед подлежащим, как в вопросе. Если его нет, появляется do, does или did. Так звучит формальная речь и выступления.|We had never seen this. → Never had we seen this. He realised only later. → Only later did he realise.
Never [have I/I have] heard such an excuse. / Not only [did the stream fail/the stream failed], but the recording vanished. / At no point [was he/he was] asked to check it. / Only later [did we realise/we realised] the cable was loose. / Rarely [do we notice/we notice] a weak rule until it breaks. / Under no circumstances [should anyone/anyone should] unplug it.
Hold a review meeting. One of you defends naming the cleaner and the other opposes it. Agree on a three-sentence public statement.|Используйте хотя бы две инверсии и признайте один сильный довод другой стороны.|Not only did … but … • At no point was … • Only when … did we …
Write a 150–180 word incident report. Separate facts from assumptions, use three inversions and recommend one change with a named role responsible for it.
"""


def build():
    dates = {'pelageya': '2027-01-11', 'zakhar-mikhail': '2027-01-18'}
    return [base.build_one(block, 'n2', dates[block.split('|')[0]]) for block in UNITS.strip().split('\n###\n')]
