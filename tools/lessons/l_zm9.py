"""Захар и Михаил 5A «The Career Switch» (21 декабря) — работа и карьера: девушка уходит из банка, чтобы делать компьютерные игры.
Повторяет слова из 4D (loyal, supporter, atmosphere, to influence) в новом контексте и связывает карьеру с технологиями (их любимая тема с первого урока).
Грамматика (новая для них): глагольные модели — verb + -ing (avoid, can't stand, consider, keep, suggest), verb + to (decide, afford, manage, expect, refuse),
предлог + -ing (good at, look forward to, instead of), глаголы со сменой смысла (remember, forget, stop, try, regret), It's worth / There's no point + -ing.
Сюжет: подкаст о смене профессии → блог героини о собеседовании → игра «собеседование», обсуждение и дебаты о работе."""
from flex import *

DATE = '2026-12-21'


def zakhar_mikhail():
    return std({
        'id': 'zakhar-mikhail-9', 'prefix': 'zm9', 'owner': 'zakhar-mikhail', 'code': '5A', 'title': 'The Career Switch', 'level': 'B1+ → B2', 'category': 'Work & careers',
        'minutes': '90 min', 'grammar': "Verb patterns: verb + -ing / verb + to · preposition + -ing · remember, forget, stop, try, regret · It's worth / There's no point + -ing", 'date': DATE,
        'meta': {'privateLive': True},
        'gvp': {'g': "verb patterns: verb + -ing (avoid, can't stand, consider, keep, suggest); verb + to-infinitive (decide, afford, manage, expect, refuse); preposition + -ing; "
                     "remember / forget / stop / try / regret with a change in meaning; It's worth / There's no point + -ing",
                'v': 'work and careers', 'p': 'word stress: career, promotion, salary, internship'},
        'eyebrow': 'IRIS SCHOOL · Захар и Михаил · урок 5A', 'tags': ['B1+ → B2', 'Work & careers', 'Discussion', 'Verb patterns'],
        'lead': "Lena had a safe, well-paid job at a bank — and she couldn't stand it. Today she designs computer games. "
                "You listen to her story on a careers podcast, read about the job interview she almost missed, learn when to say «doing» and when «to do» — "
                "«I avoided talking about it», «I couldn't afford to lose my salary» — and then play the interview game and debate what matters more: money or passion.",
        'think': ('What did you want to be when you were a child? Has your dream job changed since then — and why?',
                  'Кем вы хотели стать в детстве? Изменилась ли с тех пор работа мечты — и почему?', ['When I was a child, I wanted to be…', 'Now I would like to…', 'What changed was…']),
        'aims': ['understand a podcast about changing careers', 'use 10 words about work and careers', 'choose between «doing» and «to do» after verbs and prepositions',
                 'take part in a job interview, a discussion and a debate'],
        'listen': {'title': 'the careers podcast', 'task': 'A podcast called «Second Start». Listen once: what is the conversation mainly about?', 'task_ru': 'О чём в основном этот разговор?',
                   'head': 'Podcast: «Second Start» — from banker to game designer', 'names': {'m4': 'Host', 'f4': 'Lena Orlova', 'm3': 'Caller Ilya'}, 'emoji': '🎙️',
                   'lines': [('m4', "Welcome to Second Start, the podcast about people who changed their careers. My guest today is Lena Orlova. Three years ago, she had a well-paid job at a bank. Today she designs computer games. Lena, why did you decide to leave?"),
                             ('f4', "Well, the salary was great, but I couldn't stand doing the same reports every day. I kept thinking: is this it for the next forty years? My parents influenced my first choice a lot. They wanted me to have a safe job."),
                             ('m4', 'So what did you do?'),
                             ('f4', "At first, nothing. I avoided talking about it, even with my friends. Then one evening I stopped to look at a poster for a game design course, and I remember thinking: why not? I tried learning to code online, and I loved it."),
                             ('m4', 'Was it hard to quit?'),
                             ('f4', "Very. I couldn't afford to lose my salary, so I kept working at the bank and studied at night. It took me a year. Then I applied for an internship at a small game studio. I didn't expect to get it, but I did."),
                             ('m4', 'We have a caller. Ilya, go ahead.'),
                             ('m3', "Hi, Lena. I'm twenty-two and I work in sales. I'm considering changing careers, but everyone says it's too risky. What do you suggest doing?"),
                             ('f4', "Don't stop learning. Try doing a small project first, before you give up your job. And remember to talk to people who already do the job. My biggest supporter was a designer I met at a conference."),
                             ('m3', 'Do you ever regret leaving the bank?'),
                             ('f4', "Never. I earn less, but the atmosphere at the studio is amazing, and job satisfaction is worth much more than money. Well, on most days!")],
                   'gist': ('What is the conversation mainly about?', ['how Lena changed her career', 'how to get a job at a bank', 'how to make computer games'], 0),
                   'details': [('Why did Lena leave the bank?', ["She couldn't stand doing the same reports.", 'The salary was too low.', 'The bank closed her department.'], 0),
                               ('Who influenced her first choice of job?', ['her parents', 'her teacher', 'her friends'], 0),
                               ('How did she start?', ['She tried learning to code online.', 'She went back to university.', 'She found a job at a studio at once.'], 0),
                               ("Why didn't she quit at once?", ["She couldn't afford to lose her salary.", 'Her boss refused to let her go.', 'She was afraid of computers.'], 0),
                               ('What does Lena suggest Ilya should do first?', ['try doing a small project', 'quit his job immediately', 'go back to university'], 0)],
                   'notes': [('Changing careers took her', ['a year', 'one year', '1 year'], '.'), ('She applied for an', ['internship'], 'at a small game studio.'),
                             ('Ilya is', ['twenty-two', '22'], 'and works in sales.'), ('Her biggest', ['supporter'], 'was a designer she met at a conference.')]},
        'vocab': {'title': 'work and careers', 'theme': 'Work and careers', 'cards': [
            ('to apply for', 'to ask officially for a job or a place on a course', 'подать заявку (на работу)', 'I applied for three jobs last week.', '📨'),
            ('a CV', 'a document about your education and work experience', 'резюме', 'Send us your CV by Friday.', '📄'),
            ('an internship', 'a short period of work to get experience, often for students', 'стажировка', 'She did an internship at a game studio.', '🎓'),
            ('a salary', 'the money you get for your work every month', 'зарплата, оклад', 'The salary was good, but the job was boring.', '💰'),
            ('a promotion', 'a move to a more important job in the same company', 'повышение', 'He got a promotion after two years.', '📈'),
            ('to quit', 'to leave your job because you decide to', 'уволиться, бросить', 'I quit my job to start a business.', '🚪'),
            ('a deadline', 'the time by which you must finish something', 'срок сдачи, дедлайн', 'We missed the deadline by one day.', '⏰'),
            ('job satisfaction', 'the good feeling you get from work you like', 'удовлетворённость работой', 'Job satisfaction matters more than money.', '😊'),
            ('work-life balance', 'enough time for both your job and your private life', 'баланс работы и личной жизни', 'Remote work can improve your work-life balance.', '⚖️'),
            ('a career change', 'moving to a completely different kind of work', 'смена профессии', 'A career change at thirty is not too late.', '🔀')],
            'match': [('the money you get for your work every month →', 'a salary', ['a salary', 'a CV', 'a deadline'], ''),
                      ('a move to a more important job in the same company →', 'a promotion', ['a promotion', 'an internship', 'a career change'], ''),
                      ('to leave your job because you decide to →', 'to quit', ['to quit', 'to apply for', 'to influence'], ''),
                      ('the time by which you must finish something →', 'a deadline', ['a deadline', 'a salary', 'an atmosphere'], ''),
                      ('a short period of work to get experience →', 'an internship', ['an internship', 'a promotion', 'a supporter'], '')],
            'gaps': [('I', ['applied'], 'for three jobs last week.'), ('Send us your', ['CV'], 'by Friday.'), ('He got a', ['promotion'], 'after two years.'),
                     ('We missed the', ['deadline'], 'by one day.')]},
        'notice': ("Look at what Lena says. Which form comes after each verb: «doing» or «to do»?", 'Какая форма идёт после каждого глагола: «doing» или «to do»?',
                   ["I couldn't stand <mark>doing</mark> the same reports.", 'I <mark>avoided talking</mark> about it.', "I couldn't <mark>afford to lose</mark> my salary.",
                    "I didn't <mark>expect to get</mark> it.", 'I <mark>remember thinking</mark>: why not?', '<mark>Remember to talk</mark> to people who already do the job.'],
                   [("After avoid, can't stand and consider we use…", ['the -ing form', 'to + infinitive', 'the past simple'], 0),
                    ('After afford, expect and decide we use…', ['to + infinitive', 'the -ing form', 'the past participle'], 0),
                    ('«I remember thinking» is about…', ['a memory of the past', 'something to do in the future', 'a rule at work'], 0)]),
        'grammar': {'title': 'verb patterns: -ing or to?', 'head': "I avoided talking · I couldn't afford to lose · I remember thinking / Remember to talk",
                    'idea': 'После одних глаголов идёт <b>-ing</b>, после других — <b>to + глагол</b>. Это нужно запоминать списками. '
                            "① <b>глагол + -ing</b>: avoid, enjoy, can't stand, consider, keep, mind, suggest, give up — I <b>avoided talking</b> about it. "
                            '② <b>глагол + to</b>: decide, afford, manage, expect, refuse, hope, plan, offer — I <b>decided to leave</b>. '
                            '③ После <b>предлога</b> всегда -ing: good <b>at solving</b>, interested <b>in changing</b>, <b>instead of giving</b>, look forward <b>to hearing</b>. '
                            '④ Смысл меняется: <b>remember / forget to do</b> — не забыть сделать (потом); <b>remember doing</b> — помнить, как делал (раньше). '
                            '<b>stop doing</b> — перестать; <b>stop to do</b> — остановиться, чтобы сделать. <b>try to do</b> — стараться; <b>try doing</b> — попробовать как способ. '
                            "⑤ <b>It's worth</b> / <b>There's no point</b> + -ing: It's worth trying.",
                    'choose': [('Глагол + -ing', "I can't stand doing reports. I'm considering changing careers."), ('Глагол + to', "I couldn't afford to lose my salary. I decided to leave."),
                               ('Предлог + -ing', "I'm good at solving problems. I look forward to hearing from you."),
                               ('remember / forget', 'Remember to send your CV! (потом) · I remember meeting her. (раньше)'),
                               ('stop / try', 'I stopped to look at a poster. · Try doing a small project first.'),
                               ("It's worth / no point", "It's worth applying. There's no point worrying.")],
                    'rows': [[('I', 'a'), ('avoided', 'd'), ('talking', 'c'), ('about it.', 'b')], [('I', 'a'), ('decided', 'd'), ('to quit', 'c'), ('my job.', 'b')],
                             [('I', 'a'), ('look forward to', 'd'), ('hearing', 'c'), ('from you.', 'b')]],
                    'note': "look forward to + -ing: здесь to — предлог, поэтому hearing, а не hear. · would like / would love + to: I'd love to work there. · like / love / hate + -ing или to — смысл почти не меняется. · Отрицание — not перед формой: I regret not taking the job. I decided not to go.",
                    'examples': [('💼', "I'm considering applying for an internship."), ('💰', "She couldn't afford to quit her job."), ('🎮', "He's really good at designing games."),
                                 ('📧', "Don't forget to send your CV before the deadline.")],
                    'traps': [('I avoid to talk about money.', 'I avoid talking about money.', 'avoid + -ing.'), ('I decided quitting my job.', 'I decided to quit my job.', 'decide + to.'),
                              ('I look forward to hear from you.', 'I look forward to hearing from you.', 'look forward to + -ing.')],
                    'ex1': ('Put the verb in the correct form.', 'Поставьте глагол в нужную форму.', [
                        ('She avoided (talk) about it. → She avoided', ['talking'], 'about it.', 'avoid'),
                        ("I can't afford (lose) my salary. → I can't afford", ['to lose'], 'my salary.', 'afford'),
                        ('He is thinking about (change) careers. → He is thinking about', ['changing'], 'careers.', 'preposition'),
                        ("Don't forget (send) your CV! → Don't forget", ['to send'], 'your CV!', 'later'),
                        ('I remember (meet) her at a conference. → I remember', ['meeting'], 'her at a conference.', 'memory'),
                        ("It's worth (apply) for that internship. → It's worth", ['applying'], 'for that internship.', "it's worth")]),
                    'ex2': ('Put the words in order.', 'Соберите предложения.', [(['to apply', 'I decided', 'for the job.'], 'I decided to apply for the job.'),
                                                                                (['avoid', 'Try to', 'working', 'at weekends.'], 'Try to avoid working at weekends.'),
                                                                                (['forward to', 'I look', 'hearing', 'from you.'], 'I look forward to hearing from you.')])},
        'part2': {'key': 'read', 'label': 'Reading', 'title': "Lena's blog", 'task': 'Read Lena\'s blog post. Why did the studio choose her?', 'task_ru': 'Почему студия выбрала Лену?',
                  'head': "The Interview I Almost Didn't Go To", 'small': "Lena Orlova's blog · about 280 words", 'text': [
                      "Everyone remembers their first real job interview. I remember feeling sick on the train. I had applied for an internship at Pixel Fox, a small game studio, and I didn't expect to hear back. Two hundred people had applied, and somehow I was one of the five on the shortlist.",
                      "The night before, I tried to prepare, but I kept changing my answers. My CV looked strange: four years at a bank and one tiny game that I had made at night. At midnight I seriously considered not going. My sister, always my biggest supporter, refused to let me give up. «There's no point worrying,» she said. «Just go and be yourself.»",
                      "The interview started badly. I forgot to switch off my phone, and it rang in the middle of my first answer. Then the art director asked me why a banker wanted to make games. Instead of giving a perfect answer, I decided to tell the truth: I couldn't stand doing work I didn't care about.",
                      "To my surprise, they loved my bank experience. «Most designers hate planning and deadlines,» the director said. «You seem to enjoy them.» A week later, they offered me the internship. The salary was half of what I earned at the bank. I accepted anyway.",
                      "My advice? Stop trying to look perfect — interviewers can always see it. And if you are thinking of leaving a job you don't love, it's worth trying something small first. Three years later, I have had a promotion, and I am still loyal to the studio that gave me a chance."],
                  'tf': [('Lena was one of five people on the shortlist.', True), ('She felt calm and relaxed before the interview.', False), ('Her sister suggested staying at home.', False),
                         ('The studio liked her experience at the bank.', True), ('Her first salary at the studio was higher than at the bank.', False)],
                  'gaps': ('Find the verb patterns in the blog.', 'Найдите в тексте глагольные модели.', [('The night before, I tried to prepare, but I', ['kept changing'], 'my answers', ''),
                                                                                                         ('My sister', ['refused to let'], 'me give up', ''),
                                                                                                         ('I', ['forgot to switch off'], 'my phone', '')])},
        'extra': [('interview', 'Game', 'the interview game', '10 min', lambda ids:
                   rubric('a', 'Interview game! Take turns: one of you is the interviewer, the other is the candidate. Read the question and complete the answer with the correct form. Then give a real, longer answer about yourself — a point for each correct verb pattern.',
                          'Игра «собеседование»: по очереди задавайте вопросы и отвечайте. За каждую правильную форму — балл.')
                   + escape(ids, [('💼', 'Question 1', '«What do you enjoy doing at work or school?» → I really enjoy ___ (work) in a team. →', ['working']),
                                  ('🎯', 'Question 2', '«Where do you see yourself in five years?» → I hope ___ (become) a team leader. →', ['to become']),
                                  ('😬', 'Question 3', '«What is your weakness?» → I try to avoid ___ (leave) things until the last minute. →', ['leaving']),
                                  ('🤝', 'Question 4', '«Why should we hire you?» → I am good at ___ (solve) problems. →', ['solving'])])
                   + lines(ids, ['Interviewer: What do you enjoy…?', 'Candidate: I really enjoy…', 'Interviewer: What would you avoid…?', 'Candidate: I am good at… and I hope to…'])),
                  ('discussion', 'Discussion', 'work, money and passion', '25 min', lambda ids:
                   rubric('a', '<b>Discussion lesson.</b> Answer level by level. Rules: give a reason and an example; use at least two verb patterns in every answer (I enjoy…, I would never agree to…, It\'s worth…); your partner asks the follow-up.',
                          'Урок-обсуждение: причина + пример; в каждом ответе хотя бы две глагольные модели; партнёр задаёт уточняющий вопрос.')
                   + discussion(ids, [
                       ('Level 1 · You and work', 'Уровень 1: личные вопросы', [
                           ('What kind of work do you enjoy doing — and what can you not stand doing?', 'Why?'), ('Who has influenced your ideas about work the most?', 'What did they advise you to do?'),
                           ('Have you ever had a job interview or an exam you will never forget?', 'What do you remember feeling?'),
                           ('Would you rather work in an office, at home or travel a lot?', 'What would you miss in the other options?')]),
                       ('Level 2 · Opinions: careers and companies', 'Уровень 2: мнения', [
                           ('Is it worth doing an unpaid internship?', 'Who can afford to do one, and who cannot?'), ('Should people stay loyal to one company for many years?', 'What do they gain and what do they lose?'),
                           ('Which is more important in a job: the salary, the atmosphere or job satisfaction?', 'Has your answer changed over time?'),
                           ('How will AI change the jobs that people do?', 'Which jobs would you avoid choosing today?')]),
                       ('Level 3 · Controversial', 'Уровень 3: спорные вопросы', [
                           ('Should parents influence what their children study?', 'When does advice become pressure?'),
                           ('Is it better to choose a safe job or to follow your dream?', 'What would you regret more later?'),
                           ('Should companies stop asking for a university degree?', 'What should they look at instead?'),
                           ('Is a four-day working week a good idea for everyone?', 'Who might refuse to accept it?'),
                           ('Should a CV be checked by AI before a human sees it?', 'Is it fair to the candidates?')])],
                       ['A job you love is better than a job that pays well.', 'Everybody should change careers at least once.', 'Working from home is better than working in an office.',
                        'University is not necessary for a good career.', 'AI will take more jobs than it creates.'],
                       DISCUSS_PHRASES)),
                  ('debate', 'Debate', 'the big debate', '12 min', lambda ids:
                   rubric('a', 'Formal debate. Zakhar is FOR, Mikhail is AGAINST (then swap). 1 minute opening each → 2 minutes free debate → 30 seconds closing. The teacher is the judge and notes the best verb pattern.',
                          'Формальные дебаты: вступление по минуте, 2 минуты свободного спора, заключение по 30 секунд.')
                   + debate('Job satisfaction is more important than a high salary.',
                            ["Nobody can stand doing boring work for forty years.", 'Happy people work better and avoid burning out.', 'Lena earns less, but she would never agree to go back.'],
                            ["You can't afford to follow your dream if you can't pay the rent.", 'A good salary lets you enjoy life outside work.', 'Many people manage to find satisfaction in hobbies instead of work.'],
                            ["It's worth remembering that…", 'I refuse to believe that…', 'Imagine having to…', 'I do see your point, but…', "There's no point pretending that…"])
                   + lines(ids, ['My side: …', 'Opening (1 minute): …', 'My best verb pattern: …', 'Closing: …']))],
        'mix': {'title': 'a careers forum', 'task': 'Posts on a careers forum with mistakes. Correct them.', 'task_ru': 'Сообщения на форуме о карьере с ошибками. Исправьте.',
                'items': [('I really enjoy to work with people. →', ['I really enjoy working with people.']), ("I can't afford losing this job. →", ["I can't afford to lose this job.", 'I cannot afford to lose this job.']),
                          ('I look forward to start my new job. →', ['I look forward to starting my new job.']), ('She suggested to send my CV again. →', ['She suggested sending my CV again.'])]},
        'auction': [('I avoided talking about my plans.', True, ''), ('I avoided to talk about my plans.', False, 'I avoided talking about my plans.'), ('She decided to quit her job.', True, ''),
                    ('She decided quitting her job.', False, 'She decided to quit her job.'), ("He's good at solving problems.", True, ''),
                    ("He's good at solve problems.", False, "He's good at solving problems."), ("It's worth applying for the internship.", True, ''),
                    ("It's worth to apply for the internship.", False, "It's worth applying for the internship.")],
        'pron': {'title': 'word stress', 'task': 'Career words often have the stress in an unexpected place: ca-REER, pro-MO-tion, SA-la-ry, IN-tern-ship. Press 🔊 and repeat.', 'task_ru': 'Ударение в словах о карьере: ca-REER, pro-MO-tion, SA-la-ry, IN-tern-ship.',
                 'list': [('I applied for an internship.', 'I ap<u>PLIED</u> for an <u>IN</u>ternship'), ('She got a promotion.', 'she got a pro<u>MO</u>tion'),
                          ('What about the salary?', 'what about the <u>SA</u>lary'), ("It's a career change.", "it's a ca<u>REER</u> change")]},
        'speaking': {'title': 'quick questions', 'questions': ['What do you enjoy doing in your free time that could become a job?', 'What would you refuse to do, even for a very high salary?',
                                                            'Is there anything you regret not learning at school?', 'What do you always forget to do?',
                                                            'Which job would you never consider doing? Why?', 'What are you looking forward to doing next year?'],
                     'phrases': ['I really enjoy…-ing', 'I would refuse to…', 'I regret not…-ing', 'I keep forgetting to…', "It's worth…-ing", "I'm looking forward to…-ing"],
                     'task': ('Debate: is job satisfaction more important than a high salary?', 'Дебаты: что важнее — удовольствие от работы или зарплата?')},
        'task': {'task': 'Job interview role-play. The tech company «NovaPlay» is looking for a junior game tester. Zakhar is the interviewer, Mikhail is the candidate — then swap. The interviewer prepares five questions, the candidate prepares a short story about himself. Use at least six verb patterns each. The teacher decides who gets the job!',
                 'task_ru': 'Ролевая игра «собеседование»: один — интервьюер, другой — кандидат, потом поменяйтесь. Минимум шесть глагольных моделей у каждого.',
                 'plan': ['Greeting and introduction: …', 'Experience: I have managed to…', 'Strengths: I am good at…-ing', 'Weakness: I tend to… / I try to avoid…-ing', 'Questions for the company: …', 'Closing: I look forward to…-ing'],
                 'report': ['I would like to apply for…', 'I really enjoy…-ing', 'I have never refused to…', 'I am interested in…-ing', 'I look forward to hearing from you.']},
        'writing': {'title': 'a cover letter', 'task': 'Write a short cover letter (7–8 sentences) for an internship you would really like to do. Use at least five verb patterns, including «look forward to + -ing».',
                    'task_ru': 'Короткое сопроводительное письмо на стажировку мечты: минимум пять глагольных моделей, включая look forward to + -ing.',
                    'example': "Dear Ms Smith, I would like to apply for the internship at your game studio. I have always enjoyed playing and testing games, and last year I managed to make a small game of my own. I am good at finding bugs, and I never mind working late before a deadline. I decided to apply because I am interested in learning from professionals. I am ready to start in January. I look forward to hearing from you. Best wishes, Alex.",
                    'placeholders': ['Dear…,', 'I would like to apply for…', 'I have always enjoyed…', 'Last year I managed to…', 'I am good at…', 'I decided to apply because…', 'I look forward to hearing from you.']},
        'cans': [('I can understand a podcast about changing careers', 'понять подкаст о смене профессии'), ('I can use 10 words about work and careers', 'использовать 10 слов по теме'),
                 ('I can choose between «doing» and «to do» after verbs and prepositions', 'выбирать между doing и to do'), ('I can take part in a job interview, a discussion and a debate', 'участвовать в собеседовании, обсуждении и дебатах')],
        'hw': {'words_select': [('the money you get for your work every month →', 'a salary', ['a salary', 'a deadline', 'a CV'], ''), ('to leave your job because you decide to →', 'to quit', ['to quit', 'to apply for', 'to boo'], ''),
                                ('a move to a more important job in the same company →', 'a promotion', ['a promotion', 'an internship', 'a sell-out'], '')],
               'listen': [('salary', 'salary', ['salary', 'celery', 'gallery']), ('career', 'career', ['career', 'carrier', 'Korea']), ('promotion', 'promotion', ['promotion', 'motion', 'emotion'])],
               'words_gaps': [('a career', ['change'], ''), ('job', ['satisfaction'], ''), ('work-life', ['balance'], '')],
               'gaps': ('Put the verb in the correct form.', 'Поставьте глагол в нужную форму.', [("I can't stand (wait) in queues. → I can't stand", ['waiting'], 'in queues.', ''),
                                                                                                  ('We managed (finish) before the deadline. → We managed', ['to finish'], 'before the deadline.', ''),
                                                                                                  ('She is interested in (become) a designer. → She is interested in', ['becoming'], 'a designer.', ''),
                                                                                                  ('Remember (switch off) your phone. → Remember', ['to switch off'], 'your phone.', ''),
                                                                                                  ("There's no point (worry). → There's no point", ['worrying'], '.', '')]),
               'fix': [('I avoid to work at weekends. →', ['I avoid working at weekends.']), ('He refused helping me. →', ['He refused to help me.']),
                       ('I look forward to meet you. →', ['I look forward to meeting you.'])],
               'order': [(['to quit', 'She decided', 'her job.'], 'She decided to quit her job.'), (['worth', "It's", 'trying', 'something new.'], "It's worth trying something new.")]},
        'case': {'bad': [('I avoid to talk about money.', 'I avoid talking about money.'), ('I decided quitting my job.', 'I decided to quit my job.'), ('I look forward to hear from you.', 'I look forward to hearing from you.')],
                 'ok': ["I couldn't stand doing the same reports.", "I couldn't afford to lose my salary.", 'I remember feeling sick on the train.', "It's worth trying something small first."]},
    })


def build():
    return [zakhar_mikhail()]
