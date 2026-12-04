"""Захар и Михаил 5A «Lights Out at the Derby» (21 декабря) — техника и загадки: на «умном» стадионе посреди дерби гаснет свет.
Продолжает тему болельщиков из 4D (sell-out, atmosphere, supporters, to boo, to influence) и переходит к технологиям (их любимая тема с первого урока).
Грамматика (новая для них): догадки о прошлом — must / might / may / could / can't / couldn't have + V3, have been + -ing, have been + V3 (пассив).
Сюжет: эксперт по кибербезопасности гадает в радиоэфире, что случилось → официальный отчёт клуба раскрывает правду → детективная игра, обсуждение и дебаты об ИИ."""
from flex import *

DATE = '2026-12-21'


def zakhar_mikhail():
    return std({
        'id': 'zakhar-mikhail-9', 'prefix': 'zm9', 'owner': 'zakhar-mikhail', 'code': '5A', 'title': 'Lights Out at the Derby', 'level': 'B1+ → B2', 'category': 'Tech & mysteries',
        'minutes': '90 min', 'grammar': "Past modals of deduction: must / might / may / could / can't / couldn't have + V3 · must have been + -ing · must have been + V3 (passive)", 'date': DATE,
        'meta': {'privateLive': True},
        'gvp': {'g': "past modals of deduction: must / might / may / could / can't / couldn't have + past participle; have been + -ing; have been + past participle (passive)",
                'v': 'technology failures and cyber-security', 'p': 'weak «have» /əv/ in past modals'},
        'eyebrow': 'IRIS SCHOOL · Захар и Михаил · урок 5A', 'tags': ['B1+ → B2', 'Tech mystery', 'Discussion', 'Past modals'],
        'lead': "In the 78th minute of a sold-out derby, the lights at a brand-new «smart» stadium go out and the giant screen says GAME OVER. Was it a hacker? A bug? A power cut? "
                "You listen to an expert guessing on the radio, read the club's official report, learn how to make guesses about the past — «It must have crashed», «It can't have been a power cut» — "
                "and then solve mysteries and debate how much we should trust AI.",
        'think': ('Has technology ever let you down at the worst possible moment — a phone, a laptop, an app, a smart device? What happened?',
                  'Подводила ли вас техника в самый неподходящий момент? Что случилось?', ['Once my… crashed when…', 'The worst moment was…', 'I think it happened because…']),
        'aims': ['understand an expert guessing what caused a stadium blackout', 'use 10 words about technology failures', "make guesses about the past with must / might / can't have", 'solve mysteries and debate the role of AI'],
        'listen': {'title': 'the radio show', 'task': 'A radio show the morning after the blackout. Listen once: does the expert know what happened?', 'task_ru': 'Эксперт знает, что случилось?',
                   'head': 'Radio: «The night the arena went dark»', 'names': {'m4': 'Host', 'f4': 'Dr Vera Lind', 'm3': 'Caller Denis'}, 'emoji': '📻',
                   'lines': [('m4', "Welcome back. Last night, in the seventy-eighth minute of the derby at the new Northern Arena, everything went dark. Forty-five thousand supporters, no lights, and the giant screen showing two words: game over. With me is the cyber-security expert Doctor Vera Lind. Vera, what happened?"),
                             ('f4', "Well, we don't know yet, but it can't have been a simple power cut. The backup generator should start in seconds, and it didn't. Something must have told it not to."),
                             ('m4', 'So, a hacker?'),
                             ('f4', "Possibly. Someone might have hacked into the system. The whole stadium is run by one AI system, so one security breach is enough. But hackers usually want money, and nobody has asked for any."),
                             ('m4', 'Our caller Denis was in the stadium. Denis?'),
                             ('m3', "Hi. It was crazy. Just before the lights went out, the screen froze for a second. I thought, the system must have crashed. And the turnstiles were locked, so we couldn't leave for twenty minutes. People were booing, and the atmosphere turned really angry."),
                             ('f4', "That's interesting. If the screen froze first, the system might have been rebooting. Big systems often restart after a software update."),
                             ('m4', 'In the middle of a match?'),
                             ('f4', "Exactly. Nobody would plan that for a match. Someone may have scheduled the update for the wrong time."),
                             ('m3', 'And the game over message? Somebody must have written it.'),
                             ('f4', "True. It could have been a joke left by a programmer. Or a message from a hacker. We'll know when the club publishes its report.")],
                   'gist': ('Does the expert know what happened?', ['No — she suggests several possible explanations.', 'Yes — she is sure it was a hacker.', 'Yes — she says it was a normal power cut.'], 0),
                   'details': [('Why does Vera think it was not a simple power cut?', ["The backup generator didn't start.", 'The lights came back very quickly.', 'There was no storm that night.'], 0),
                               ('Why does she doubt the hacker idea?', ['Nobody has asked for money.', 'The system is impossible to hack.', 'Hackers never attack stadiums.'], 0),
                               ('What did Denis notice just before the blackout?', ['The screen froze.', 'The turnstiles opened.', 'The fans started singing.'], 0),
                               ('What might the system have been doing?', ['rebooting after an update', 'showing a video', 'counting the fans'], 0),
                               ('Who could have left the game over message?', ['a programmer or a hacker', 'the referee', 'a supporter'], 0)],
                   'notes': [('About', ['forty-five thousand', '45,000', '45 000', '45000'], 'supporters were in the dark.'), ("The fans couldn't leave for", ['twenty minutes', '20 minutes'], '.'),
                             ('Big systems often restart after a software', ['update'], '.'), ('The message could have been a', ['joke'], 'left by a programmer.')]},
        'vocab': {'title': 'when technology fails', 'theme': 'Technology failures and cyber-security', 'cards': [
            ('a glitch', 'a small, sudden problem with a machine or a system', 'сбой, глюк', 'A glitch switched off the lights.', '⚡'), ('to crash', '(of a computer) to stop working suddenly', '«упасть», зависнуть', 'My laptop crashed during the exam.', '💥'),
            ('to reboot', 'to switch a computer off and on again', 'перезагрузить', 'Have you tried rebooting it?', '🔄'), ('a software update', 'a new version of a computer program', 'обновление программы', 'The update was installed at night.', '💾'),
            ('a bug', 'a mistake in a computer program', 'ошибка в программе, баг', 'The programmers found a bug.', '🐛'), ('a hacker', 'a person who breaks into computer systems', 'хакер', 'A hacker stole the data.', '👨‍💻'),
            ('to hack into', 'to get into a computer system illegally', 'взломать', 'Someone hacked into the system.', '🔓'), ('a security breach', 'a situation when someone gets into a system who should not', 'взлом, нарушение безопасности', 'The bank reported a security breach.', '🚨'),
            ('a backup generator', 'a machine that makes electricity when the main power fails', 'резервный генератор', 'The backup generator started in seconds.', '🔋'), ('to restore', 'to bring something back to how it was before', 'восстановить', 'Power was restored after twenty minutes.', '🛠️')],
            'match': [('a mistake in a computer program →', 'a bug', ['a bug', 'a backup', 'a breach'], ''), ('to switch a computer off and on again →', 'to reboot', ['to reboot', 'to restore', 'to hack into'], ''),
                      ('a person who breaks into computer systems →', 'a hacker', ['a hacker', 'a supporter', 'a referee'], ''), ('to get into a computer system illegally →', 'to hack into', ['to hack into', 'to crash', 'to boo'], ''),
                      ('to bring something back to how it was before →', 'to restore', ['to restore', 'to reboot', 'to influence'], '')],
            'gaps': [('My laptop', ['crashed'], 'during the exam.'), ('Have you tried', ['rebooting'], 'it?'), ('Power was', ['restored'], 'after twenty minutes.'), ('The programmers found a', ['bug', 'glitch'], 'in the code.')]},
        'notice': ("Look at Vera's and Denis's guesses. How do they talk about something they did not see?", 'Как они говорят о том, чего не видели сами?',
                   ["It <mark>can't have been</mark> a simple power cut.", 'Something <mark>must have told</mark> it not to.', 'Someone <mark>might have hacked</mark> into the system.',
                    'The system <mark>might have been rebooting</mark>.', 'Someone <mark>may have scheduled</mark> the update for the wrong time.'],
                   [('«must have told» means the speaker is…', ['almost sure it happened', 'sure it did not happen', 'talking about the future'], 0),
                    ("«can't have been» means the speaker is…", ['almost sure it did NOT happen', 'saying it was not allowed', 'talking about now'], 0),
                    ('After must / might / can\'t + have we use…', ['the past participle (V3)', 'the past simple', 'the infinitive with to'], 0)]),
        'grammar': {'title': 'past modals of deduction', 'head': "It must have crashed · It might have been a hacker · It can't have been a power cut",
                    'idea': 'Когда мы не видели, что случилось, но делаем вывод по фактам, используем <b>модальный глагол + have + V3</b>. '
                            '① <b>must have + V3</b> — почти уверены, что ДА: The system <b>must have crashed</b>. '
                            '② <b>might / may / could have + V3</b> — возможно: A hacker <b>might have done</b> it. '
                            "③ <b>can't / couldn't have + V3</b> — почти уверены, что НЕТ: It <b>can't have been</b> a power cut. "
                            '④ Действие в процессе — <b>have been + -ing</b>: It <b>must have been rebooting</b>. Пассив — <b>have been + V3</b>: The system <b>must have been hacked</b>.',
                    'choose': [('Почти уверен: ДА (95%)', 'It must have crashed.'), ('Возможно (50%)', 'It might / may / could have been a hacker.'), ('Почти уверен: НЕТ (95%)', "It can't / couldn't have been a power cut."),
                               ('Действие в процессе', 'It must have been rebooting.'), ('Пассив', 'The system must have been hacked.')],
                    'rows': [[('It', 'a'), ('must', 'd'), ('have', 'c'), ('crashed.', 'b')], [('Someone', 'a'), ('might', 'd'), ('have hacked', 'c'), ('the system.', 'b')],
                             [('It', 'a'), ("can't", 'd'), ('have been', 'c'), ('a power cut.', 'b')]],
                    'note': "Для отрицательной догадки — can't / couldn't have, а НЕ mustn't have. · could have = «возможно», но couldn't have = «не может быть». · В речи have звучит слабо: must've, might've.",
                    'examples': [('💡', 'The lights must have gone out because of the update.'), ('👨‍💻', 'A hacker might have broken into the system.'), ('🔌', "It can't have been a power cut — the generator was fine."),
                                 ('🔄', 'The system must have been rebooting.')],
                    'traps': [('It must crashed.', 'It must have crashed.', 'После must — have + V3.'), ("It mustn't have been a hacker.", "It can't have been a hacker.", "Отрицательная догадка — can't have."),
                              ('Someone might have hack the system.', 'Someone might have hacked the system.', 'После have — V3.')],
                    'ex1': ('Rewrite the guesses with a past modal.', 'Перепишите догадки с модальным глаголом.', [
                        ("I'm sure the system crashed. → The system", ['must have crashed'], '.', '95% yes'),
                        ("I'm sure it wasn't a power cut. → It", ["can't have been", "couldn't have been", 'cannot have been'], 'a power cut.', '95% no'),
                        ('Perhaps a hacker did it. → A hacker', ['might have done', 'may have done', 'could have done'], 'it.', '50%'),
                        ("I'm sure the system was restarting. → The system", ['must have been restarting'], '.', 'continuous'),
                        ("I'm sure somebody hacked the system. → The system", ['must have been hacked'], '.', 'passive'),
                        ('Perhaps the programmer forgot. → The programmer', ['might have forgotten', 'may have forgotten', 'could have forgotten'], '.', '50%')]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['It', 'must have been', 'a software', 'update.'], 'It must have been a software update.'),
                                                                                (["can't have", 'The fans', 'seen', 'anything.'], "The fans can't have seen anything."),
                                                                                (['might have', 'Someone', 'changed', 'the settings.'], 'Someone might have changed the settings.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': 'the official report', 'task': 'Read the club\'s report. Was Vera right? What really happened?', 'task_ru': 'Права ли была Вера? Что случилось на самом деле?',
                  'head': 'Northern Arena: What Really Happened on Derby Night', 'small': "the club's official report · about 280 words", 'text': [
                      'Last Saturday, in the 78th minute of the derby, the lights at Northern Arena went out for twenty-three minutes. The match was a sell-out, and many supporters believed that the stadium must have been attacked by hackers. Our investigation shows that this was not the case.',
                      'The arena is controlled by an AI system called ARENA, which runs the lights, the screens and the turnstiles. A software update had been scheduled for 9 pm — after the final whistle. However, because of heavy snow, the kick-off was delayed by forty minutes, and nobody remembered to move the update. At exactly 9 pm, the system began to reboot in the middle of the game.',
                      'Why did the backup generator not start? The generator was working perfectly, but the system did not ask for it, because a reboot is not a power cut. The engineers on duty must have thought that the lights would come back in a minute. They did not.',
                      'And the famous GAME OVER message? It was not written by a hacker. A young programmer had added it during testing. «It was only meant to be seen by our team,» he told us. «I must have forgotten to delete it.» He might have lost his job, but the club decided to keep him: he was the one who found the problem and restored the system.',
                      'What have we learned? A smart stadium is only as smart as the people behind it. From now on, no updates can be installed on match days, and the backup generator will start automatically after thirty seconds of darkness.'],
                  'tf': [('The blackout lasted more than twenty minutes.', True), ('Hackers attacked the stadium.', False), ('The kick-off was delayed because of snow.', True),
                         ('The backup generator was broken.', False), ('The programmer lost his job.', False)],
                  'gaps': ('Find the past modals in the report.', 'Найдите в отчёте модальные глаголы о прошлом.', [('many supporters believed that the stadium', ['must'], 'have been attacked by hackers', ''),
                                                                                                                     ('The engineers on duty', ['must have thought'], 'that the lights would come back', ''),
                                                                                                                     ('«I', ['must have forgotten'], 'to delete it.»', '')])},
        'extra': [('detective', 'Game', 'the detective chain', '8 min', lambda ids:
                   rubric('a', 'Detective chain! Zakhar and Mikhail take turns: read the clue and make a guess about the past. The teacher gives a point for each correct modal — and a bonus point for a second, different explanation.',
                          'Детективная цепочка: по очереди делайте догадку о прошлом по уликам. Бонус — за второе объяснение.')
                   + escape(ids, [('🔦', 'Clue 1', "The door was open, but the lock wasn't broken. → The thief ___ a key. →", ['must have had', 'must have used']),
                                  ('🧊', 'Clue 2', 'The ice cream in the freezer is soft. → The power ___ off for hours. →', ['must have been']),
                                  ('📵', 'Clue 3', "He didn't answer — maybe he was asleep. → He ___ sleeping. →", ['might have been', 'may have been', 'could have been']),
                                  ('✈️', 'Clue 4', 'She was in Sochi all week. → She ___ at the match in Moscow. →', ["can't have been", "couldn't have been", 'cannot have been'])])
                   + lines(ids, ['Zakhar: It must have…', "Mikhail: No, it can't have…", 'Zakhar: It might have been…', 'Mikhail: Someone must have been…'])),
                  ('discussion', 'Discussion', 'can we trust smart machines?', '25 min', lambda ids:
                   rubric('a', '<b>Discussion lesson.</b> Answer level by level. Rules: give a reason and an example; when you talk about the past, use at least one guess with must / might / can\'t have; your partner asks the follow-up.',
                          'Урок-обсуждение: причина + пример; говоря о прошлом — хотя бы одна догадка с must / might / can\'t have; партнёр задаёт уточняющий вопрос.')
                   + discussion(ids, [
                       ('Level 1 · You and technology', 'Уровень 1: личные вопросы', [
                           ('Which piece of technology could you not live without?', 'What would you do if it stopped working for a week?'), ('What is the worst tech failure you have ever had?', 'What must have caused it, looking back?'),
                           ('Do you use any smart devices at home?', 'Do you trust them completely?'), ('Have you ever lost important files or photos?', 'Could you have prevented it?')]),
                       ('Level 2 · Opinions: smart cities and stadiums', 'Уровень 2: мнения', [
                           ('Should a whole stadium be run by one AI system?', 'What are the advantages and the risks?'), ('Who should be responsible when an AI system makes a mistake?', 'The programmer, the company or the user?'),
                           ('Should companies tell the public about every security breach?', 'Why might some companies hide them?'),
                           ('Is it fair to fire a person for one mistake like the GAME OVER message?', 'When should a company give a second chance?')]),
                       ('Level 3 · Controversial', 'Уровень 3: спорные вопросы', [
                           ('Should «ethical hackers» be paid to attack company systems?', 'Is breaking in ever the right thing to do?'),
                           ('Will AI referees and AI coaches make sport better or worse?', 'What would fans lose?'),
                           ('Should every smart system have a big red «off» button for humans?', 'Who should be allowed to press it?'),
                           ('Are we becoming too dependent on technology?', 'What skills have people already lost?'),
                           ('Should governments limit how much of a city can be controlled by AI?', 'What could happen in the worst case?')])],
                       ['Smart stadiums are better for fans.', 'AI will make fewer mistakes than people.', 'People who make big tech mistakes should lose their jobs.', 'Every system can be hacked.', 'We are too dependent on technology.'],
                       DISCUSS_PHRASES)),
                  ('debate', 'Debate', 'the big debate', '12 min', lambda ids:
                   rubric('a', 'Formal debate. Zakhar is FOR, Mikhail is AGAINST (then swap). 1 minute opening each → 2 minutes free debate → 30 seconds closing. The teacher is the judge and notes the best guess about the past.',
                          'Формальные дебаты: вступление по минуте, 2 минуты свободного спора, заключение по 30 секунд.')
                   + debate('Stadiums, airports and other big public places should never be fully controlled by AI.',
                            ['One bug can put thousands of people in danger.', 'The blackout must have been terrifying for families with children.', 'Humans can make decisions in situations nobody planned for.'],
                            ['The blackout was caused by people, not by the AI.', 'AI systems can react faster than any human.', 'A good system with a backup is safer than tired staff.'],
                            ['What must have happened is…', "It can't have been the AI alone that…", 'Look at the facts:…', 'I do see your point, but…', 'The real question is…'])
                   + lines(ids, ['My side: …', 'Opening (1 minute): …', 'My best guess about the past: …', 'Closing: …']))],
        'mix': {'title': 'a tech forum', 'task': 'Posts on a tech forum with mistakes. Correct them.', 'task_ru': 'Сообщения на форуме с ошибками. Исправьте.',
                'items': [('The system must crashed. →', ['The system must have crashed.']), ("It mustn't have been a hacker. →", ["It can't have been a hacker.", "It couldn't have been a hacker."]),
                          ('Someone might have change the settings. →', ['Someone might have changed the settings.', 'Someone may have changed the settings.', 'Someone could have changed the settings.']),
                          ('The stadium must have hacked. →', ['The stadium must have been hacked.'])]},
        'auction': [('The system must have crashed.', True, ''), ('The system must crashed.', False, 'The system must have crashed.'), ("It can't have been a power cut.", True, ''),
                    ("It mustn't have been a power cut.", False, "It can't have been a power cut."), ('A hacker might have broken into the system.', True, ''),
                    ('A hacker might have broke into the system.', False, 'A hacker might have broken into the system.'), ('The data must have been stolen.', True, ''),
                    ('The data must have stolen.', False, 'The data must have been stolen.')],
        'pron': {'title': 'weak «have»', 'task': 'In past modals «have» is weak: /əv/. «must have» sounds like «MUST-uv». Press 🔊 and repeat.', 'task_ru': 'В этих конструкциях have звучит слабо: /əv/.',
                 'list': [('It must have crashed.', 'it <u>MUST</u> əv <u>CRASHED</u>'), ('He might have forgotten.', 'he <u>MIGHT</u> əv for<u>GOT</u>ten'),
                          ("It can't have been a hacker.", "it <u>CAN'T</u> əv bin a <u>HACK</u>er"), ('They could have been sleeping.', 'they <u>COULD</u> əv bin <u>SLEEP</u>ing')]},
        'speaking': {'title': 'quick guesses', 'questions': ['Your friend has not answered your messages all day. Why?', 'The office is cold and dark this morning. What has happened?',
                                                            'A famous app stopped working for six hours last year. What might have caused it?', 'Your neighbour suddenly has a new car and a new phone. Why?',
                                                            'The final score was 7–0. What must the losing coach have thought?', 'Your laptop is very slow today. What might have happened?'],
                     'phrases': ['He / She must have…', "It can't have been…", 'They might have been…-ing', 'It could have been… or…', 'Someone must have…'],
                     'task': ('Debate: should big public places be fully controlled by AI?', 'Дебаты: можно ли доверить ИИ стадионы и аэропорты?')},
        'task': {'task': 'You are the investigators. Another strange night at Northern Arena: at half-time all the hot dogs disappeared, and the club mascot was found asleep in the VAR room. Together, decide what must, might and can\'t have happened. Then each of you presents your version in 2 minutes. The teacher chooses the most convincing one.',
                 'task_ru': 'Вы — следователи. Придумайте, что должно было, могло и не могло случиться, и представьте свою версию за 2 минуты.',
                 'plan': ['The facts: …', 'What must have happened: …', 'What might have happened: …', "What can't have happened: …", 'Our conclusion: …'],
                 'report': ['Our investigation shows that…', 'The mascot must have…', "It can't have been… because…", 'Someone might have been…-ing when…']},
        'writing': {'title': 'a news report', 'task': 'Write a short news report (7–8 sentences) about a strange tech failure — a smart home, an app, a car or a stadium. Use at least five past modals, including one with «been + -ing» and one passive.',
                    'task_ru': 'Короткая новость о странном сбое техники: минимум пять модальных глаголов о прошлом.',
                    'example': "Yesterday every smart speaker in our building started playing music at 3 am. At first, people thought that a neighbour must have been having a party. But it can't have been a party: the music was coming from every flat. Some residents believe the system might have been hacked. Experts disagree. They say the company must have sent a faulty software update during the night. The speakers could also have been reacting to a radio signal. Either way, nobody got much sleep.",
                    'placeholders': ['Yesterday…', 'At first, people thought…', "But it can't have been…", 'Some believe the system might have been…', 'Experts say… must have…', 'It could also have been…', 'Either way…']},
        'cans': [('I can understand an expert guessing what happened', 'понять догадки эксперта'), ('I can use 10 words about technology failures', 'использовать 10 слов по теме'),
                 ("I can make guesses about the past with must / might / can't have", 'делать выводы о прошлом'), ('I can take part in a discussion and a debate', 'участвовать в обсуждении и дебатах')],
        'hw': {'words_select': [('a mistake in a computer program →', 'a bug', ['a bug', 'a hacker', 'a backup'], ''), ('to switch a computer off and on again →', 'to reboot', ['to reboot', 'to crash', 'to hack into'], ''),
                                ('to bring something back to how it was before →', 'to restore', ['to restore', 'to update', 'to boo'], '')],
               'listen': [('glitch', 'glitch', ['glitch', 'itch', 'glitter']), ('generator', 'generator', ['generator', 'generation', 'general']), ('breach', 'breach', ['breach', 'beach', 'bridge'])],
               'words_gaps': [('a software', ['update'], ''), ('a backup', ['generator'], ''), ('a security', ['breach'], '')],
               'gaps': ('Rewrite the guesses with a past modal.', 'Перепишите догадки с модальным глаголом.', [("I'm sure he forgot. → He", ['must have forgotten'], '.', ''),
                                                                                                                  ("I'm sure it wasn't Zakhar. → It", ["can't have been", "couldn't have been", 'cannot have been'], 'Zakhar.', ''),
                                                                                                                  ('Maybe she lost her phone. → She', ['might have lost', 'may have lost', 'could have lost'], 'her phone.', ''),
                                                                                                                  ("I'm sure they were sleeping. → They", ['must have been sleeping'], '.', ''),
                                                                                                                  ("I'm sure the files were deleted. → The files", ['must have been deleted'], '.', '')]),
               'fix': [('The system must crashed. →', ['The system must have crashed.']), ("It mustn't have been a hacker. →", ["It can't have been a hacker.", "It couldn't have been a hacker."]),
                       ('The data must have stolen. →', ['The data must have been stolen.'])],
               'order': [(['must have', 'Someone', 'forgotten', 'the password.'], 'Someone must have forgotten the password.'), (["can't have", 'It', 'been', 'a power cut.'], "It can't have been a power cut.")]},
        'case': {'bad': [('It must crashed.', 'It must have crashed.'), ("It mustn't have been a hacker.", "It can't have been a hacker."), ('The data must have stolen.', 'The data must have been stolen.')],
                 'ok': ['The system must have crashed.', "It can't have been a power cut.", 'A hacker might have broken into the system.', 'The system must have been rebooting.']},
    })


def build():
    return [zakhar_mikhail()]
