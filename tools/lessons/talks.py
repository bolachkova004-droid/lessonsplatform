"""Вопросы для обсуждения: после слов (v) и после грамматики (g) — чтобы новый материал сразу выводить в речь.
Правило преподавателя (2026-12-12): такие вопросы есть в КАЖДОМ уроке каждого ученика. kit.std берёт их отсюда, если в уроке нет ключа talk;
урок с датой от 2026-12-14 без вопросов не соберётся. Элемент — 'вопрос' или ('вопрос', 'начало ответа')."""

T = {}


def add(lid, v, g):
    T[lid] = {'v': v, 'g': g}


# ---------------------------------------------------------------- A0–A2
add('mussa-5',
    [('Is there a towel in your bathroom now?', 'Yes, there is… / No, there isn\'t…'), ('What do you have for breakfast?', 'For breakfast I have…'),
     ('Is your kitchen big or small?', 'My kitchen is…'), ('Where is your key now?', 'My key is in / on…')],
    [('What is there in your kitchen?', 'There is a… There are two…'), ('Are there any towels in your car?', 'Yes, there are… / No, there aren\'t…'),
     ('Is there a car park near your work?', 'Yes, there is… / No, there isn\'t…'), ('Ask your teacher about her home: «Is there…? Are there…?»', 'Is there a…? Are there any…?')])

add('pelageya-10',
    [('Can you play the piano? Can you draw?', 'Yes, I can… / No, I can\'t…'), ('Who in your family can sing or dance?', 'My… can…'),
     ('What do you practise every day?', 'Every day I practise…'), ('What is your talent?', 'My talent is…')],
    [('Do you write neatly or badly?', 'I write…'), ('Who in your family drives fast? Who drives carefully?', 'My… drives…'),
     ('Do you sing well? Do you dance well?', 'I sing… / I dance…'), ('Tell your teacher about a friend: what does she do well?', 'She… very well / beautifully.')])

add('pelageya-11',
    [('Do you like markets? What can you buy at a winter market?', 'At a winter market you can buy…'), ('What is the best present for a child: a teddy bear or a book?', 'I think… is…'),
     ('Is your coat warm? Is it heavy?', 'My coat is…'), ('What is expensive in your town? What is cheap?', '… is expensive. … is cheap.')],
    [('Compare your scarf and your hat. Which is warmer?', 'My… is warmer than my…'), ('Compare two shops in your town. Which is cheaper? Which is better?', '… is cheaper than…'),
     ('Which is more beautiful: winter or summer? Why?', 'I think… is more beautiful than…'), ('Compare this New Year and last New Year. Is it better or worse?', 'This year is better / worse because…')])

add('varya-10',
    [('Were you nervous or shy on your first day at a new school?', 'I was… because…'), ('Is it easy to make friends at your school?', 'It is easy / difficult because…'),
     ('What club would you like to join?', 'I would like to join… because…'), ('Have you ever got lost? Who did you ask for help?', 'Once I got lost in… I asked…')],
    [('A new girl is in your class. What should she do on the first day?', 'She should… She shouldn\'t…'), ('Your friend is worried about a test. What advice can you give?', 'You should…'),
     ('Should students have a phone at school? Why?', 'I think students should / shouldn\'t…'), ('Ask your teacher for advice: «Should I…?»', 'Should I…?')])

add('olya-7',
    [('How do you usually celebrate New Year?', 'We usually…'), ('Do you like fireworks? Do you stay up late on New Year\'s Eve?', 'I like / don\'t like… I stay up until…'),
     ('Who do you invite to your festive dinner?', 'I invite…'), ('What is a nice New Year tradition in your family?', 'Our tradition is…')],
    [('What are you going to decorate this year?', 'I\'m going to decorate…'), ('What presents are you going to buy? For whom?', 'I\'m going to buy… for…'),
     ('Are you going to cook something special? What?', 'Yes, I\'m going to… / No, I\'m not going to…'), ('What resolution are you going to make?', 'Next year I\'m going to…')])

add('efim-6',
    [('Have you ever been to a science fair? What models did you see?', 'I saw a model of…'), ('Is your room tidy? Do you tidy up every day?', 'My room is… I tidy up…'),
     ('What do you keep in your cupboard?', 'In my cupboard there is / are…'), ('Can you fix things? What did you fix last time?', 'I can fix… Last time I fixed…')],
    [('What were you doing at 7 o\'clock yesterday evening?', 'At 7 o\'clock I was…'), ('What was your family doing when you came home yesterday?', 'My mum was… My dad was…'),
     ('Be a detective! Ask your teacher: «What were you doing at…?»', 'What were you doing at…?'), ('What were you doing when something funny happened?', 'I was… when…')])

add('vladimir-6',
    [('How often do you have a release at work?', 'We have a release every…'), ('Do you have a backup of your photos? Where?', 'Yes, I keep a backup… / No, I don\'t…'),
     ('Tell me about a bug you found. What went wrong?', 'Once I found a bug in… It…'), ('How often do you change your password?', 'I change it every…')],
    [('What will you do if the server goes down on Saturday?', 'If the server goes down, I will…'), ('What will happen if you forget your password?', 'If I forget my password, I\'ll…'),
     ('What will you do if a client calls you at night?', 'If a client calls me at night, I\'ll…'), ('Make a Plan B for tomorrow: «If…, I\'ll…»', 'If it rains, I\'ll… If…, I\'ll…')])

add('sasha-7',
    [('Would you like to work in an open-plan office? Why?', 'I would / wouldn\'t like to because…'), ('Which perk is the best: a free lunch, a gym or a day off?', 'For me, the best perk is…'),
     ('What are you in charge of at work or at home?', 'I\'m in charge of…'), ('How many meetings do you have a week? Are they useful?', 'I have… They are…')],
    [('If you were the boss, what perks would you give people?', 'If I were the boss, I\'d give…'), ('What would you do if you had a day off tomorrow?', 'If I had a day off, I\'d…'),
     ('If you could change one rule at your work or school, what would it be?', 'If I could, I\'d change…'), ('Would you be a good boss? Why?', 'I would / wouldn\'t be a good boss because…')])

add('vika-9',
    [('Why did the men want to go ashore?', 'They wanted to go ashore because…'), ('Who was the leader of the pirates? Did the men trust him?', 'The leader was… They…'),
     ('Where did Jim hide? Why?', 'Jim hid in / behind…'), ('Would you like to row a boat to a strange island? Why?', 'I would / wouldn\'t like to because…')],
    [('What was Jim doing while the men were rowing?', 'While the men were rowing, Jim was…'), ('What was happening when Jim heard the voices?', 'Jim was… when he heard…'),
     ('What were you doing yesterday when someone called you?', 'I was… when…'), ('Imagine you were on the island. What were you doing while Jim was hiding?', 'While Jim was hiding, I was…')])

# ---------------------------------------------------------------- B1
add('yulia-k-8',
    [('Have you ever given up something and then started again?', 'I gave up… but then…'), ('Have you ever missed an opportunity? What happened?', 'Once I missed a chance to…'),
     ('When you look back, what was a turning point for you?', 'Looking back, a turning point was…'), ('Do you agree that it\'s never too late to learn something new?', 'I agree / don\'t agree because…')],
    [('What do you wish you had now?', 'I wish I had…'), ('What do you wish you\'d known before your first job?', 'I wish I\'d known…'),
     ('What do you wish the people around you would do (or stop doing)?', 'I wish my… would…'), ('Imagine a second chance: what would you do differently?', 'I wish I had… Then I would…')])

add('olya-b1-7',
    [('Have you ever met someone important by chance?', 'I met… by chance when…'), ('Who do you keep in touch with from school? Who have you lost touch with?', 'I still keep in touch with… I lost touch with…'),
     ('Tell me about a day that turned out better than you expected.', 'It turned out…'), ('Do you remember phone boxes? Did you use them?', 'I remember… / I used them to…')],
    [('What would have happened if you hadn\'t chosen your profession?', 'If I hadn\'t…, I would have…'), ('Think of a lucky moment. What if it hadn\'t happened?', 'If I hadn\'t…, I wouldn\'t have…'),
     ('What would your life have been like if you had grown up in another country?', 'If I had grown up in…, I would have…'), ('Is there a twist of fate in your family story?', 'If my grandparents hadn\'t…, …')])

add('sasha-b1-7',
    [('Do you usually stick to your New Year resolutions?', 'I usually… / I find it hard to…'), ('Is willpower or a good habit more important? Why?', 'I think… is more important because…'),
     ('Which habit would you like to take up?', 'I\'d like to take up…'), ('What are you looking forward to this winter?', 'I\'m looking forward to…')],
    [('What do you want to give up doing next year?', 'I want to give up… -ing'), ('What have you decided to start doing?', 'I\'ve decided to…'),
     ('What do you enjoy doing in January? What do you hate doing?', 'I enjoy… -ing. I hate… -ing.'), ('What do you promise to do next year?', 'I promise to… and I\'ll try not to…')])

add('ekaterina-8',
    [('What gives you job satisfaction?', 'I get job satisfaction when…'), ('Would you like to be self-employed? What are the risks?', 'I would / wouldn\'t because… The risk is…'),
     ('Which jobs are in demand in your city?', '… are in demand because…'), ('Have you ever felt stuck in a rut? What did you do?', 'I felt stuck when… so I…')],
    [('If you could choose any job tomorrow, what would you choose?', 'If I could choose, I\'d…'), ('If you didn\'t need to earn money, would you still work?', 'If I didn\'t need…, I would…'),
     ('Your friend wants a career change. What advice would you give?', 'If I were you, I\'d…'), ('If you could turn your passion into a job, what would it be?', 'If I could, I\'d…')])

add('iola-8',
    [('What single-use things do you use every day?', 'Every day I use…'), ('Do you have a reusable cup or bag?', 'Yes, I always… / No, but I could…'),
     ('What could you cut down on to reduce waste?', 'I could cut down on…'), ('How often do you get takeaway food? What about the packaging?', 'I get takeaway… The packaging is…')],
    [('What will happen if everyone uses reusable cups?', 'If everyone uses…, …will…'), ('Would you buy food in plastic unless there was no other option?', 'I won\'t buy… unless…'),
     ('What will you change as soon as the challenge starts?', 'As soon as it starts, I\'ll…'), ('Will you try the challenge as long as your family joins you?', 'I\'ll try it as long as…')])

add('milana-8',
    [('Who is your favourite inventor? What did they come up with?', 'My favourite inventor is… who came up with…'), ('What gadget is the most handy in your home?', 'The most handy gadget is…'),
     ('How would you improve your phone or your kitchen?', 'I would improve… by…'), ('Why do some ideas take off and others don\'t?', 'Some ideas take off because…')],
    [('Describe a gadget which you use every day.', 'It\'s a gadget which / that…'), ('Who is the person who helps you most with new ideas?', 'It\'s my… who…'),
     ('Describe the place where you feel most creative.', 'It\'s the place where…'), ('Invent a gadget! Explain it: «It\'s a thing which…»', 'It\'s a thing which… It\'s for people who…')])

add('marina-8',
    [('Did you have a dacha or a summer house as a child?', 'Yes, we had… / No, but my friends…'), ('What did you grow or pick there?', 'We grew… We picked…'),
     ('Which smell or song brings back memories of your childhood?', '… brings back memories of…'), ('Were your summers carefree? What do you miss?', 'They were… I miss…')],
    [('What did you use to do every summer?', 'Every summer we used to…'), ('What would your grandparents make or do?', 'My grandma would…'),
     ('What didn\'t you use to like, but like now?', 'I didn\'t use to like… but now…'), ('Compare: what did children use to do then, and what do they do now?', 'Children used to… Now they…')])

add('ksenia-8',
    [('What clues tell you that a person is exhausted?', 'If someone is exhausted, they…'), ('Have you ever overheard a strange conversation?', 'Once I overheard…'),
     ('When did you last jump to conclusions?', 'I jumped to conclusions when…'), ('Who is the most suspicious character in a film or a book you know?', 'The most suspicious is… because…')],
    [('Your neighbour\'s car has been outside all week. What might have happened?', 'They might have… / They must have…'), ('Your colleague is smiling all day. What must have happened?', 'She must have…'),
     ('Your keys are not where you left them. What can\'t have happened?', 'Somebody can\'t have… They might have…'), ('Look at your teacher\'s room or bag. Deduce what she did today.', 'You must have… You might have…')])

add('zakhar-mikhail-8',
    [('Does home advantage really matter? Why?', 'I think home advantage matters because…'), ('Would you buy a season ticket? For which team?', 'I would buy… because…'),
     ('Is it right for supporters to boo their own team?', 'I don\'t think fans should boo because…'), ('How can fans influence a match?', 'Fans can influence… by…')],
    [('What is it that you love about a sell-out stadium?', 'What I love about it is…'), ('Who was it that made you a supporter of your team?', 'It was… who…'),
     ('What I can\'t stand in football is… Finish the sentence.', 'What I can\'t stand is…'), ('Do you believe fans are the twelfth man? Use «I do believe…»', 'I do believe that…')])

add('zakhar-mikhail-9',
    [('Have you ever applied for an internship or a job? What happened?', 'I applied for… and…'), ('What is more important to you: a salary or job satisfaction?', 'For me… is more important because…'),
     ('What helps you keep a good work-life balance?', 'What helps me is…'), ('Would you quit a job with a high salary to follow your passion?', 'I would / wouldn\'t quit because…')],
    [('What do you avoid doing at work or at school?', 'I avoid… -ing'), ('What couldn\'t you afford to lose: a job, a friend, your free time?', 'I couldn\'t afford to lose…'),
     ('Do you remember feeling nervous at your first job interview?', 'I remember… -ing'), ('What do you always remember to do before an important day?', 'I always remember to…')])

# ---------------------------------------------------------------- B2
add('dmitry-9',
    [('Describe an outage you remember. What was the root cause?', 'The root cause turned out to be…'), ('When is it better to roll back than to look for a workaround?', 'It\'s better to roll back when…'),
     ('Should there be a code freeze before the New Year holidays?', 'I think a code freeze is… because…'), ('What does a blameless post-mortem look like in your team?', 'In a blameless post-mortem we…')],
    [('Tell me about a time someone admitted making a mistake. How did the team react?', 'He admitted… -ing, and the team…'), ('What did your team agree to change after the last incident?', 'We agreed to…'),
     ('Have you ever warned a colleague not to deploy on a Friday?', 'I warned him not to…'), ('Who do people usually blame for outages, and is it fair?', 'People usually blame… for… -ing')])

add('alexey-b2-7',
    [('Why do investigators often suspect an inside job first?', 'They suspect an inside job because…'), ('What makes an alibi convincing?', 'An alibi is convincing if…'),
     ('Can you rule out a suspect just because they have no motive?', 'You can\'t rule out… because…'), ('Have you ever followed a hunch that turned out to be right?', 'I had a hunch that…')],
    [('The museum alarm didn\'t go off. What must have happened?', 'Someone must have…'), ('The guard says he saw nothing. What might he have been doing?', 'He might have been… -ing'),
     ('The portrait must have been taken at night. Why do you think so?', 'It must have been… because…'), ('Who can\'t have done it, in your opinion? Why?', 'The cleaner can\'t have… because…')])

add('pasha-8',
    [('What precautions do you take before a trip?', 'Before a trip I always…'), ('Which risks do people tend to underestimate?', 'People tend to underestimate…'),
     ('Have you ever done something reckless? How did it end?', 'Once I… It ended…'), ('In hindsight, what is a lesson learned from last year?', 'In hindsight, I realise…')],
    [('What do you wish you\'d done differently on a past trip?', 'I wish I\'d…'), ('Finish the sentence: «If only I hadn\'t…»', 'If only I hadn\'t…'),
     ('What should the rescued sailor have done differently?', 'He should have… He shouldn\'t have…'), ('What do you wish your friends or family would do more often?', 'I wish they would…')])

add('darya-4',
    [('How do you praise effort, not just results?', 'I usually say…'), ('What is a strength of one of your students? And an area to work on?', 'Her strength is… An area to work on is…'),
     ('How do you keep a child on track when they lose interest?', 'To keep them on track, I…'), ('What does a growth mindset look like in a 7-year-old?', 'A child with a growth mindset…')],
    [('Make this softer: «Your homework is bad.»', 'Your homework seems to be a bit… You might want to…'), ('How would you ask a parent to help at home?', 'I was wondering if you could…'),
     ('Give tactful feedback to a child who talks too much in class.', 'It would be great if you…'), ('Which softening phrase do you use most? In which situation?', 'I tend to say… when…')])
