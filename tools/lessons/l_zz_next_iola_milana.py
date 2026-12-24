"""Иола 5B «The Skill Swap» (second conditional, после 4C first conditional и 5A Library of Things) ·
Милана 4B «The Street That Changed» (used to / would, после 4A Museum of Failed Ideas).
Структура урока та же, что в l_zz_follow.py."""
import importlib.util
import os

_spec = importlib.util.spec_from_file_location('follow_base', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'l_zz_follow.py'))
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)

# focus|gist|gap1|gap2|sentence to build|3 questions|card A|card B|twist|cue|reply
base.TASKS = {row[0]: row[1:] for row in (line.split('|') for line in """iola|Real or imagined? If I have time, I’ll come — это возможно. If I had time, I would come — сейчас времени нет, мы только представляем. Would не ставим сразу после if.|Why does Leo say no at first?|If I [had] more time, I would help.~have|She would [join] if it was free.~join|I would join if it was free|What would you teach if you had one free evening a week?|Should every member have to teach something?|Which skill would you learn first if distance didn’t matter?|You want to join, but you work on Saturdays and you feel shy. Ask what you could do.|You organise the swap. Classes are on Wednesdays and Saturdays. Helpers can also set up chairs. Find a place for your partner.|The library is now closed on Wednesdays. Find another place and say what would happen if nobody offered a room.|What would you offer?|If I had time, I would teach cooking.
milana|Состояние или повторяющееся действие? I used to have a dog — только used to. We used to walk и We would walk — подходят оба. Would нужен понятный контекст прошлого.|What has happened to the courtyard?|There [used] to be a bench here.~use|Every summer we [would] play outside until nine.~will|Did you use to play outside|What did you use to do after school?|Were neighbours friendlier in the past? Why?|Would you give up a parking space for a garden?|You lived on this street as a child. You remember a bench, a tree and a corner shop. Say what you would do there.|You moved here last month. Ask what used to be here and whether people used to know their neighbours.|Now you are a driver who needs the parking space. Disagree politely and suggest a compromise.|Did you use to play outside?|Yes, we would play until dark.""".splitlines())}
base.CONTEXT = {row[0]: row[1:] for row in (line.split('|') for line in """iola|Let’s _ lessons: you teach me and I teach you.|Cooking is a useful _.|What can you _ the group?|I have never played before. I am a _.|There is no _. The class is free.|A good teacher is _ with new students.
milana|Our _ downstairs has a friendly dog.|Children play in the _ between the buildings.|I buy bread at the _.|Let’s sit on this _.|Please _ the door. The bell is broken.|I _ my old school friends.""".splitlines())}

UNITS = """
iola|5B|B1|The Skill Swap
Last time you wrote rules for lending things. Now imagine a swap where people share skills instead. What would you offer?
swap:обмениваться;skill:навык;offer:предлагать;beginner:новичок;fee:плата;patient:терпеливый
Mia|Leo|Would you join a skill swap at the library?|I’d like to, but I don’t think I have anything to offer.|You repair bikes every weekend. If you taught one class, people would come.|If I had more time, I would. I work on Saturdays.|What if the class was on a Wednesday evening?|Then I could do it. Would I have to be a great teacher?|No, just patient. Most people are complete beginners.|All right. But if someone asked about electric bikes, I would send them to a shop.
What does Leo repair?~Bikes~Phones~Chairs / When does he work?~On Saturdays~On Wednesdays~On Sundays / What quality does Mia ask for?~Patience~Speed~A certificate / Which question would he pass to a shop?~One about electric bikes~One about tyres~One about the price
The library in Mia’s town started its skill swap with twelve volunteers. There was no fee. Each person who taught for one hour could join another class. // The cooking class was full in two days, but nobody signed up for Mr Orlov’s chess lesson. He changed the title from Chess for Players to Your First Game of Chess, and seven beginners came. // The organisers now have a new problem. Some people want to learn but say they have nothing to teach. Under the present rule, they cannot join. A volunteer thinks that setting up chairs or making tea should count too.
What could teachers do?~Join another class~Earn money~Borrow a bike / What helped the chess lesson?~A new title~A lower fee~A new room / Who is left out at the moment?~People with nothing to teach~Cooks~Chess players
Second conditional|Это воображаемая ситуация сейчас или в будущем. После if ставим Past Simple, во второй части would или could и глагол без to. Прошедшая форма здесь не про прошлое.|If I had more time, I would teach a class. → What would you teach if you had time?
If I [had/would have] a free evening, I would join. / I [would teach/will teach] cooking if I knew more. / If Leo didn’t work on Saturdays, he [could/can] help. / What would you do if nobody [came/would come]? / If she [was/would be] more patient, she would enjoy teaching. / We would need a bigger room if twenty people [joined/join].
Plan a skill swap for your town. Choose three classes, then decide what someone with nothing to teach could do.|Объясните каждый выбор и обсудите, что бы вы сделали, если бы пришло слишком много людей.|If we had …, we could … • I’d offer … because … • What would you do if …?
Write 80–100 words. If you could learn any skill for free, what would you choose? Use three second conditionals and three new words.
###
milana|4B|B1|The Street That Changed
Last time you improved a failed invention. Now think about a place that has changed. What did your street look like when you were seven?
neighbour:сосед;courtyard:двор;corner shop:магазинчик у дома;bench:скамейка;knock on:постучать в;miss:скучать по
Vera|Tim|Gran, was this courtyard always a car park?|No. There used to be two benches and a big lime tree right here.|What did people do in the evenings?|We would sit outside and talk until it got dark.|Didn’t you use to watch television?|We did, but only one family had a good one, so we would all knock on their door.|That sounds crowded. Do you miss it?|I miss the neighbours. I don’t miss queuing at the corner shop.
What used to be where the cars are?~Benches and a tree~A shop~A school / When did people sit outside?~In the evenings~At noon~Early in the morning / Why did they visit one family?~They had a good television~They sold bread~They had a garden / What does Vera not miss?~Queuing~The neighbours~The tree
Tim showed his class an old photo of the courtyard. In 1985 children used to play there every afternoon. Their parents didn’t use to phone them. They would shout from the window when dinner was ready. // The corner shop has become a café. The former owner’s daughter works there now. She remembers that her father used to write down what customers owed in a blue notebook. He would wait until payday. // Not everyone wants the old courtyard back. One resident needs her parking space because she drives to a night shift. The class is now drawing a plan with four parking spaces and one bench under a new tree.
How did parents call their children?~From the window~By phone~With a bell / Who works in the café now?~The former owner’s daughter~Tim~Vera / Why does one resident need parking?~She drives to a night shift~She owns two cars~She runs the shop
Used to and would|Used to описывает то, что раньше было так, а теперь нет. Would тоже подходит для повторявшихся действий в прошлом, но не для состояний: there used to be, I used to have. После did и didn’t пишем use to без d.|There used to be a tree. We would sit under it. Did you use to play here?
There [used to/would] be a lime tree here. / When I was small, we [would/use to] sit outside every evening. / My gran [used to/would] have a tiny radio. / Did you [use to/used to] play in the courtyard? / I didn’t [use to/used to] like our neighbour. / She [used to/would] live near the shop.
Interview each other about a place you knew as children. Find one change you like and one thing you would bring back.|Задайте уточняющий вопрос после каждого ответа.|There used to be … • We would … • Did you use to …? • I don’t miss …
Write 80–100 words about a place that has changed. Use used to three times, would twice and three new words.
"""


def build():
    dates = {'iola': '2027-01-18', 'milana': '2027-01-11'}
    return [base.build_one(block, 'n2', dates[block.split('|')[0]]) for block in UNITS.strip().split('\n###\n')]
