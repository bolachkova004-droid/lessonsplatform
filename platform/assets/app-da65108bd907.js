(function () {
'use strict';
var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var low = function (s) { return String(s == null ? '' : s).toLowerCase().replace(/[’‘`]/g, "'").replace(/\s+/g, ' ').trim(); };
var clean = function (s) { return low(s).replace(/^[\s"«“]+|[\s.!?,;:"»”]+$/g, ''); };
var toks = function (s) { return clean(s).replace(/[,;:!?."«»“”()]/g, ' ').split(/\s+/).filter(Boolean); };
var IRREG = ('be was/were been|become became become|begin began begun|break broke broken|bring brought brought|build built built|buy bought bought|catch caught caught|choose chose chosen|come came come|cost cost cost|cut cut cut|do did done|draw drew drawn|drink drank drunk|drive drove driven|eat ate eaten|fall fell fallen|feel felt felt|fight fought fought|find found found|fly flew flown|forget forgot forgotten|forgive forgave forgiven|freeze froze frozen|get got got|give gave given|go went gone|grow grew grown|hang hung hung|have had had|hear heard heard|hide hid hidden|hit hit hit|hold held held|hurt hurt hurt|keep kept kept|know knew known|lay laid laid|lead led led|learn learnt/learned learnt/learned|leave left left|lend lent lent|let let let|lie lay lain|lose lost lost|make made made|mean meant meant|meet met met|pay paid paid|put put put|read read read|ride rode ridden|ring rang rung|rise rose risen|run ran run|say said said|see saw seen|sell sold sold|send sent sent|set set set|shake shook shaken|shine shone shone|shoot shot shot|show showed shown|shut shut shut|sing sang sung|sink sank sunk|sit sat sat|sleep slept slept|speak spoke spoken|spend spent spent|stand stood stood|steal stole stolen|stick stuck stuck|swim swam swum|take took taken|teach taught taught|tear tore torn|tell told told|think thought thought|throw threw thrown|understand understood understood|wake woke woken|wear wore worn|win won won|write wrote written|bite bit bitten|blow blew blown|burn burnt/burned burnt/burned|dig dug dug|dream dreamt/dreamed dreamt/dreamed|feed fed fed|light lit lit|quit quit quit|seek sought sought|split split split|spread spread spread|bet bet bet|bend bent bent|bleed bled bled|breed bred bred|deal dealt dealt|flee fled fled|forbid forbade forbidden|grind ground ground|kneel knelt knelt|lean leant/leaned leant/leaned|leap leapt/leaped leapt/leaped|overcome overcame overcome|prove proved proven/proved|sew sewed sewn|shrink shrank shrunk|smell smelt/smelled smelt/smelled|spell spelt/spelled spelt/spelled|spill spilt/spilled spilt/spilled|spin spun spun|strike struck struck|swear swore sworn|sweep swept swept|swing swung swung|undo undid undone|upset upset upset|withdraw withdrew withdrawn').split('|');
var IR = {}, IR_PAST = {}, IR_PP = {};
IRREG.forEach(function (row) {
var p = row.split(' '), base = p[0];
IR[base] = { past: p[1].split('/'), pp: p[2].split('/') };
p[1].split('/').forEach(function (x) { (IR_PAST[x] = IR_PAST[x] || []).push(base); });
p[2].split('/').forEach(function (x) { (IR_PP[x] = IR_PP[x] || []).push(base); });
});
var VOW = /[aeiou]/;
function analyse(w) {
w = low(w);
var out = [];
var add = function (b, k) { if (b && b.length > 1) out.push({ base: b, kind: k }); };
if (IR[w]) add(w, 'base');
if (IR_PAST[w]) IR_PAST[w].forEach(function (b) { add(b, 'past'); });
if (IR_PP[w]) IR_PP[w].forEach(function (b) { add(b, 'pp'); });
if (w === 'is' || w === 'am' || w === 'are') add('be', w === 'is' ? 's' : 'base');
if (w === 'has') add('have', 's');
if (w === 'does') add('do', 's');
if (w === 'goes') add('go', 's');
if (/ing$/.test(w) && w.length > 4) {
var st = w.slice(0, -3);
add(st, 'ing'); add(st + 'e', 'ing');
if (/(.)\1$/.test(st)) add(st.slice(0, -1), 'ing');
if (/y$/.test(st)) add(st.slice(0, -1) + 'ie', 'ing');
}
if (/ied$/.test(w)) add(w.slice(0, -3) + 'y', 'past');
else if (/ed$/.test(w) && w.length > 3) {
var s2 = w.slice(0, -2);
add(s2, 'past'); add(w.slice(0, -1), 'past');
if (/(.)\1$/.test(s2)) add(s2.slice(0, -1), 'past');
}
if (/ies$/.test(w)) add(w.slice(0, -3) + 'y', 's');
else if (/(sh|ch|ss|x|o|z)es$/.test(w)) add(w.slice(0, -2), 's');
else if (/[^s]s$/.test(w) && w.length > 2) add(w.slice(0, -1), 's');
add(w, 'base');
return out;
}
function verbRelation(u, a) {
var A = analyse(a), U = analyse(u);
for (var i = 0; i < A.length; i++)
for (var j = 0; j < U.length; j++)
if (A[i].base === U[j].base && A[i].kind !== 'base' || A[i].base === U[j].base && U[j].kind !== 'base')
return { base: A[i].base, want: kindOf(a, A[i].base), got: kindOf(u, U[j].base) };
return null;
}
function kindOf(w, base) {
w = low(w);
if (w === base) return 'base';
var ir = IR[base];
if (ir) {
var past = ir.past.indexOf(w) >= 0, pp = ir.pp.indexOf(w) >= 0;
if (past && pp) return 'pastpp';
if (past) return 'past';
if (pp) return 'pp';
}
if (/ing$/.test(w)) return 'ing';
if (/ed$/.test(w)) return 'pastpp';
if (/s$/.test(w)) return 's';
return 'other';
}
var KIND = { base: 'начальная форма (V1)', s: 'форма с -s', past: 'вторая форма (V2, прошедшее)', pp: 'третья форма (V3)', pastpp: 'форма на -ed (V2/V3)', ing: 'форма на -ing', other: 'другая форма' };
function forms(base) {
var ir = IR[base];
return ir ? '<b>' + esc(base) + ' → ' + esc(ir.past.join('/')) + ' → ' + esc(ir.pp.join('/')) + '</b> (неправильный глагол)' : '';
}
var MODALS = /^(can|could|must|might|may|should|will|would|shall|'ll|'d|mustn't|can't|couldn't|shouldn't|won't|wouldn't|cannot|needn't|had better|ought to)$/;
var DOAUX = /^(do|does|did|don't|doesn't|didn't)$/;
var HAVE = /^(have|has|had|'ve|'d|haven't|hasn't|hadn't)$/;
var BE = /^(am|is|are|was|were|be|been|being|'m|'re|'s|isn't|aren't|wasn't|weren't)$/;
var GERUND_V = /^(enjoy|enjoys|enjoyed|mind|finish|finished|avoid|suggest|suggested|admit|admitted|deny|denied|keep|kept|practise|practice|consider|miss|imagine|risk|stop|stopped|like|love|hate|prefer|start|began|begin|go on|carry on|give up|look forward to|be used to|get used to|can't stand|it's worth|spend|recommend)$/;
var INF_V = /^(want|wants|wanted|decide|decided|hope|hoped|plan|planned|agree|agreed|refuse|refused|promise|promised|need|needed|would like|'d like|learn|learnt|manage|managed|offer|offered|afford|seem|seems|choose|chose|expect|expected|forget|forgot|try|tried|arrange|arranged|intend|threaten|pretend|attempt|fail|failed|tend|deserve|ask|asked|tell|told|warn|warned|advise|advised|allow|allowed|encourage|invite)$/;
var SUBJ3 = /^(he|she|it|this|that|everyone|everybody|nobody|somebody|someone|my \w+|his \w+|her \w+|the \w+)$/;
var PREPS = ['in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'about', 'into', 'onto', 'since', 'during', 'until', 'till', 'over', 'under', 'after', 'before', 'through', 'across', 'along', 'among', 'between', 'off', 'out', 'up', 'down', 'towards', 'without', 'within', 'per', 'like', 'as', 'than'];
var ARTS = ['a', 'an', 'the'];
var DAYS = /^(monday|tuesday|wednesday|thursday|friday|saturday|sunday|weekdays|the weekend|weekends|my birthday|christmas day|new year's day)/;
var MONTHS = /^(january|february|march|april|may|june|july|august|september|october|november|december|spring|summer|autumn|winter|the morning|the afternoon|the evening|\d{4}|the \d+(st|nd|rd|th) century|the past|the future)/;
var CLOCK = /^(\d+(:\d+)?\s*(o'clock|am|pm|a\.m\.|p\.m\.)?|night|noon|midnight|the weekend|the moment|the end|the same time|lunchtime|weekends|christmas)\b/;
var TENSES = {
'Present Simple': ['V1, с he/she/it — V+s', 'привычки, факты, расписания (usually, every day, often)'],
'Present Continuous': ['am/is/are + V-ing', 'действие происходит сейчас или временно (now, at the moment, look!)'],
'Past Simple': ['V2 / V-ed', 'законченное действие в прошлом, время известно (yesterday, ago, last…, in 2015)'],
'Past Continuous': ['was/were + V-ing', 'процесс в определённый момент прошлого (at 8 pm yesterday, while…, when…)'],
'Present Perfect': ['have/has + V3', 'результат к настоящему моменту или опыт, время не важно (already, yet, ever, never, just, since, for)'],
'Present Perfect Continuous': ['have/has been + V-ing', 'действие длится с прошлого до сейчас (for two hours, since morning)'],
'Past Perfect': ['had + V3', 'действие случилось раньше другого действия в прошлом (before, by the time, already)'],
'Future Simple': ['will + V1', 'решение в момент речи, прогноз, обещание (I think…, probably, tomorrow)'],
'be going to': ['am/is/are going to + V1', 'план или намерение; прогноз по тому, что видим'],
'Future Continuous': ['will be + V-ing', 'процесс в определённый момент будущего'],
'Passive': ['be + V3', 'важно действие, а не тот, кто его сделал'],
'Conditional (would)': ['would + V1', 'нереальная ситуация: If I were…, I would…'],
'Modal Perfect': ['must/might/can\'t + have + V3', 'догадка о прошлом: must have — почти уверены, might have — возможно, can\'t have — точно нет']
};
function isPP(w) { w = low(w); return !!IR_PP[w] || /ed$/.test(w); }
function tenseOf(s) {
var t = ' ' + low(s).replace(/[.!?,]/g, '') + ' ', m;
if (/ (must|mustn't|might|may|could|can't|couldn't|should|shouldn't) (have|has) (been )?\w+/.test(t)) return 'Modal Perfect';
if (/ (have|has|'ve|'s|haven't|hasn't) been \w+ing /.test(t)) return 'Present Perfect Continuous';
if (/ (will|'ll|won't) be \w+ing /.test(t)) return 'Future Continuous';
if (/ (am|is|are|'m|'re|'s|isn't|aren't) going to /.test(t)) return 'be going to';
if ((m = t.match(/ (had|'d|hadn't) (\w+) /)) && isPP(m[2]) && m[2] !== 'better') return 'Past Perfect';
if ((m = t.match(/ (am|is|are|was|were|be|been|being|'m|'re|isn't|aren't|wasn't|weren't) (\w+) /)) && isPP(m[2]) && !/ing$/.test(m[2])) return 'Passive';
if ((m = t.match(/ (have|has|'ve|haven't|hasn't) (\w+) /)) && isPP(m[2])) return 'Present Perfect';
if (/ (will|'ll|won't) /.test(t)) return 'Future Simple';
if (/ (would|'d|wouldn't) /.test(t)) return 'Conditional (would)';
if (/ (am|is|are|'m|'re|isn't|aren't) \w+ing /.test(t)) return 'Present Continuous';
if (/ (was|were|wasn't|weren't) \w+ing /.test(t)) return 'Past Continuous';
if (/ (did|didn't) /.test(t)) return 'Past Simple';
if (/ (do|does|don't|doesn't) /.test(t)) return 'Present Simple';
var w = toks(s);
if (w.length <= 3) {
for (var i = 0; i < w.length; i++) {
if (IR_PAST[w[i]] && !IR[w[i]] || /^(was|were)$/.test(w[i])) return 'Past Simple';
if (/^[a-z]+ed$/.test(w[i]) && w[i].length > 4) return 'Past Simple';
}
}
return '';
}
var MARKERS = [
[/\b(yesterday|ago|last (night|week|month|year|summer|winter|weekend|monday|tuesday|wednesday|thursday|friday|saturday|sunday|time)|in (19|20)\d\d|when i was)\b/, ['Past Simple', 'Past Continuous', 'Passive']],
[/\b(already|yet|ever|never|just|so far|recently|lately)\b/, ['Present Perfect', 'Past Perfect']],
[/\b(since|for (two|three|four|five|six|ten|\d+|a|many|several|ages|years|hours|weeks|months))\b/, ['Present Perfect', 'Present Perfect Continuous', 'Past Perfect']],
[/\b(now|right now|at the moment|currently|look!|listen!|these days|today)\b/, ['Present Continuous']],
[/\b(usually|always|often|every (day|morning|week|year|evening|weekend|summer)|sometimes|on (mondays|tuesdays|wednesdays|thursdays|fridays|saturdays|sundays))\b/, ['Present Simple']],
[/\b(tomorrow|next (week|month|year|summer|monday|time)|soon|in the future|tonight)\b/, ['Future Simple', 'be going to', 'Future Continuous', 'Present Continuous']],
[/\b(while|at (\d+|that moment|this time) .*yesterday)\b/, ['Past Continuous']],
[/\b(by the time|before|after)\b/, ['Past Perfect']],
[/\bif\b/, ['Conditional (would)', 'Present Simple', 'Future Simple', 'Past Simple']]
];
function marker(sentence, tense) {
var s = low(sentence);
for (var i = 0; i < MARKERS.length; i++) {
var m = s.match(MARKERS[i][0]);
if (m && MARKERS[i][1].indexOf(tense) >= 0) return m[0];
}
return '';
}
var CONFUSE = [
[['its', "it's"], "<b>its</b> — «его/её» (принадлежность), <b>it's</b> = it is / it has."],
[['your', "you're"], "<b>your</b> — «твой, ваш», <b>you're</b> = you are."],
[['their', 'there', "they're"], "<b>their</b> — «их», <b>there</b> — «там» и <i>there is/are</i>, <b>they're</b> = they are."],
[['whose', "who's"], "<b>whose</b> — «чей», <b>who's</b> = who is / who has."],
[['then', 'than'], "<b>than</b> — «чем» в сравнениях (bigger than), <b>then</b> — «потом, тогда»."],
[['much', 'many'], "<b>many</b> — с исчисляемыми (many books), <b>much</b> — с неисчисляемыми (much time, much money)."],
[['few', 'little', 'a few', 'a little'], "<b>(a) few</b> — с исчисляемыми (a few friends), <b>(a) little</b> — с неисчисляемыми (a little water)."],
[['say', 'tell', 'said', 'told', 'says', 'tells', 'saying', 'telling'], "<b>tell</b> + кому (tell me, told her), <b>say</b> + что (say hello, said that…)."],
[['make', 'do', 'made', 'did', 'does', 'makes', 'making', 'doing', 'done'], "<b>make</b> — создавать, производить (make a cake, make a mistake, make money); <b>do</b> — выполнять работу и действия (do homework, do sport, do the shopping)."],
[['who', 'which', 'that', 'whose', 'where', 'when'], "<b>who</b> — о людях, <b>which</b> — о предметах и животных, <b>that</b> — о тех и других, <b>whose</b> — «чей», <b>where</b> — о месте, <b>when</b> — о времени."],
[['some', 'any', 'no'], "<b>some</b> — в утверждениях и просьбах, <b>any</b> — в вопросах и отрицаниях, <b>no</b> = not any."],
[['since', 'for', 'ago'], "<b>since</b> — с какого момента (since 2020), <b>for</b> — как долго (for two years), <b>ago</b> — сколько времени назад (two years ago, с Past Simple)."],
[['already', 'yet', 'still', 'just'], "<b>already</b> — «уже» в утверждениях, <b>yet</b> — «уже/ещё» в вопросах и отрицаниях (в конце), <b>still</b> — «всё ещё», <b>just</b> — «только что»."],
[['this', 'these', 'that', 'those'], "<b>this/that</b> — один предмет, <b>these/those</b> — несколько; <b>this/these</b> — рядом, <b>that/those</b> — дальше."],
[['was', 'were'], "<b>was</b> — с I / he / she / it, <b>were</b> — с you / we / they (и в «If I were you»)."],
[['is', 'are', 'am'], "<b>am</b> — с I, <b>is</b> — с he / she / it и единственным числом, <b>are</b> — с you / we / they и множественным."],
[['has', 'have'], "<b>has</b> — с he / she / it, <b>have</b> — с I / you / we / they."],
[['does', 'do', "doesn't", "don't"], "<b>does / doesn't</b> — с he / she / it, <b>do / don't</b> — с I / you / we / they."],
[["mustn't", "don't have to", "doesn't have to", "needn't"], "<b>mustn't</b> — нельзя (запрет), <b>don't have to</b> — не обязательно, можно не делать."],
[['must', "can't", 'might', 'may', 'could'], "Степень уверенности: <b>must</b> — почти уверены, что да; <b>might / may / could</b> — возможно; <b>can't</b> — уверены, что нет."],
[['good', 'well'], "<b>good</b> — прилагательное (a good player), <b>well</b> — наречие (he plays well)."],
[['bored', 'boring', 'interested', 'interesting', 'tired', 'tiring', 'excited', 'exciting', 'surprised', 'surprising', 'annoyed', 'annoying'], "<b>-ed</b> — что чувствует человек (I'm bored), <b>-ing</b> — какой предмет или ситуация (the film is boring)."],
[['lend', 'borrow', 'lent', 'borrowed'], "<b>lend</b> — давать взаймы, <b>borrow</b> — брать взаймы."],
[['other', 'another', 'others'], "<b>another</b> — ещё один (единственное число), <b>other</b> — другие (+ существительное), <b>others</b> — другие (без существительного)."],
[['each', 'every', 'all'], "<b>every / each</b> + единственное число (every day), <b>all</b> + множественное (all days)."],
[['used to', 'use to', 'be used to', 'get used to'], "<b>used to + V1</b> — привычка в прошлом; после did — <b>use to</b>; <b>be / get used to + V-ing</b> — привыкнуть к чему-то."]
];
var MAKE = /^(make|makes|made|making)$/, DO = /^(do|does|did|done|doing)$/;
function confuseRule(u, a) {
u = clean(u); a = clean(a);
if ((MAKE.test(u) || MAKE.test(a)) !== (DO.test(u) || DO.test(a)) || DO.test(u) && DO.test(a)) {
if (DO.test(u) && DO.test(a)) {
if (/^(does|do)$/.test(a) && /^did$/.test(u)) return '<b>did</b> — для прошлого, а здесь настоящее время: <b>do</b> — с I / you / we / they, <b>does</b> — с he / she / it.';
if (a === 'did') return 'Здесь прошедшее время — вспомогательный глагол <b>did</b> (для всех лиц).';
if (/^(does|do)$/.test(a)) return '<b>does</b> — с he / she / it, <b>do</b> — с I / you / we / they.';
}
}
for (var i = 0; i < CONFUSE.length; i++)
if (CONFUSE[i][0].indexOf(u) >= 0 && CONFUSE[i][0].indexOf(a) >= 0) return CONFUSE[i][1];
return '';
}
function lev(a, b) {
var m = a.length, n = b.length, d = [], i, j;
for (i = 0; i <= m; i++) { d[i] = [i]; }
for (j = 0; j <= n; j++) d[0][j] = j;
for (i = 1; i <= m; i++)
for (j = 1; j <= n; j++)
{
d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
}
return d[m][n];
}
function wordDiff(u, a) {
var U = toks(u), A = toks(a), m = U.length, n = A.length, L = [], i, j;
for (i = 0; i <= m; i++) { L[i] = []; for (j = 0; j <= n; j++) L[i][j] = 0; }
for (i = m - 1; i >= 0; i--) for (j = n - 1; j >= 0; j--) L[i][j] = U[i] === A[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
var ops = [], extra = [], miss = [], prevA = '';
i = 0; j = 0;
var flush = function () {
if (extra.length || miss.length) ops.push({ u: extra.join(' '), a: miss.join(' '), prev: prevA, next: A[j] || '' });
extra = []; miss = [];
};
while (i < m || j < n) {
if (i < m && j < n && U[i] === A[j]) { flush(); prevA = A[j]; i++; j++; }
else if (j < n && (i >= m || L[i][j + 1] >= L[i + 1][j])) { miss.push(A[j]); j++; }
else { extra.push(U[i]); i++; }
}
flush();
return { ops: ops, U: U, A: A };
}
var DICT = null;
function dict() {
if (DICT) return DICT;
try { DICT = JSON.parse((document.getElementById('core-dict') || {}).textContent || '{}'); } catch (_) { DICT = {}; }
return DICT;
}
function ru(w) {
w = clean(w);
var d = dict();
if (d[w]) return d[w];
var b = w.replace(/^(to|a|an|the) /, '');
if (d[b]) return d[b];
if (d['to ' + b]) return d['to ' + b];
var A = analyse(b);
for (var i = 0; i < A.length; i++) { if (d[A[i].base]) return d[A[i].base]; if (d['to ' + A[i].base]) return d['to ' + A[i].base]; }
return '';
}
function subjectOf(before) {
var t = toks(before);
for (var i = t.length - 1; i >= 0; i--) {
if (/^(i|you|he|she|it|we|they|everyone|everybody|nobody|somebody|someone)$/.test(t[i])) return t[i];
if (i > 0 && /^(the|my|his|her|our|your|their|this|that|a|an)$/.test(t[i - 1])) return t[i - 1] + ' ' + t[i];
}
var raw = String(before || '').trim().split(/\s+/);
for (var j = raw.length - 1; j >= 0; j--) if (/^[A-Z][a-z]+$/.test(raw[j])) return raw[j];
return '';
}
var prevWord = function (s) { var t = toks(s); return t.length ? t[t.length - 1] : ''; };
var prev2 = function (s) { var t = toks(s); return t.slice(-2).join(' '); };
function explainPair(u, a, before, after, sentence) {
var pw = prevWord(before), p2 = prev2(before), nx = toks(after)[0] || '', rule;
if (MODALS.test(pw) && /^(have|be)$/.test(a) && /^(has|had|is|are|was|were|am|been|having|being)$/.test(u))
return 'После <b>' + esc(pw) + '</b> глагол всегда в начальной форме: <b>' + esc(pw) + ' ' + esc(a) + '</b> (не ' + esc(pw) + ' ' + esc(u) + ').';
if (/^mustn't$/.test(u) && /^(can't|couldn't)$/.test(a))
return '<b>mustn\'t</b> — это запрет («нельзя»), а не догадка. Если уверены, что чего-то не было или быть не может, — <b>can\'t (have)</b>.';
if ((rule = confuseRule(u, a))) return rule;
if (ARTS.indexOf(a) >= 0 && (ARTS.indexOf(u) >= 0 || !u)) {
if (a === 'an' && u === 'a') return '<b>an</b> — перед гласным звуком: an apple, an hour, an honest man.' + (nx ? ' Здесь дальше <i>' + esc(nx) + '</i>.' : '');
if (a === 'a' && u === 'an') return '<b>a</b> — перед согласным звуком: a car, a university, a one-way ticket.' + (nx ? ' Здесь дальше <i>' + esc(nx) + '</i>.' : '');
if (a === 'the') return '<b>the</b> — когда понятно, о каком именно предмете речь: его уже упоминали, он единственный (the sun, the best) или уточнён (the book on the table).';
return '<b>a / an</b> — один из многих, упоминаем впервые или говорим о профессии: I have a dog, She is a doctor.';
}
if (ARTS.indexOf(u) >= 0 && !a) return 'Артикль здесь не нужен: перед именами, городами, странами, множественным числом и неисчисляемыми в общем смысле (I like music, Dogs are clever).';
if (PREPS.indexOf(a) >= 0 && (PREPS.indexOf(u) >= 0 || !u)) {
var rest = low(after);
if (/^(in|on|at)$/.test(a)) {
if (DAYS.test(rest)) return '<b>on</b> — с днями и датами: on Monday, on 5 May, on my birthday.';
if (MONTHS.test(rest)) return '<b>in</b> — с месяцами, годами, сезонами и частями дня: in May, in 2020, in summer, in the morning.';
if (CLOCK.test(rest)) return '<b>at</b> — с точным временем и в выражениях at night, at the weekend, at the moment.';
}
var w = pw || '';
return 'Предлог тут устойчивый — его запоминают вместе со словом: <b>' + esc((w ? w + ' ' : '') + a + (nx && !w ? ' ' + nx : '')) + '</b>.';
}
if (PREPS.indexOf(u) >= 0 && !a) return 'Предлог <b>' + esc(u) + '</b> здесь лишний' + (pw ? ': после <i>' + esc(pw) + '</i> сразу идёт дополнение' : '') + '.';
var rel = verbRelation(u, a);
if (rel) {
var f = forms(rel.base), wk = rel.want, gk = rel.got;
if (MODALS.test(pw) && wk === 'base') return 'После <b>' + esc(pw) + '</b> глагол стоит в начальной форме — без to, -s и -ed: ' + esc(pw) + ' ' + esc(a) + '.';
if (DOAUX.test(pw) && wk === 'base') return 'После <b>' + esc(pw) + '</b> глагол стоит в начальной форме: время уже показывает ' + esc(pw) + ' (didn\'t go, не didn\'t went; does she like, не does she likes).';
if (pw === 'to' && wk === 'base') return 'После <b>to</b> — начальная форма глагола: to ' + esc(a) + '.';
if (HAVE.test(pw) && (wk === 'pp' || wk === 'pastpp')) return 'После <b>' + esc(pw) + '</b> нужна третья форма (V3)' + (f ? ': ' + f : ': ' + esc(rel.base) + ' → ' + esc(a)) + '.';
if (BE.test(pw) && wk === 'ing') return 'Длительное время: <b>be + глагол-ing</b> (' + esc(pw) + ' ' + esc(a) + ').';
if (BE.test(pw) && (wk === 'pp' || wk === 'pastpp')) return 'Пассив: <b>be + V3</b> — действие совершают над подлежащим' + (f ? '. ' + f : '') + '.';
if (wk === 'ing' && GERUND_V.test(pw)) return 'После <b>' + esc(pw) + '</b> глагол ставится в форму <b>-ing</b>: ' + esc(pw) + ' ' + esc(a) + '.';
if (wk === 'ing' && PREPS.indexOf(pw) >= 0) return 'После предлога (<b>' + esc(pw) + '</b>) глагол всегда с <b>-ing</b>: ' + esc(pw) + ' ' + esc(a) + '.';
if (wk === 's') {
var subj = subjectOf(before);
return 'Present Simple: с <b>he / she / it</b> (и одним человеком/предметом) глагол получает <b>-s / -es</b>' + (subj ? ' — здесь подлежащее <i>' + esc(subj) + '</i>' : '') + '.';
}
if (gk === 's' && wk === 'base') return 'Окончание <b>-s</b> нужно только с he / she / it в Present Simple. С I / you / we / they, после do / does / did и модальных глаголов — без -s.';
if (wk === 'past' || wk === 'pastpp' && !HAVE.test(pw) && !BE.test(pw)) {
var mk = marker(sentence, 'Past Simple');
return 'Здесь прошедшее время (Past Simple)' + (mk ? ' — подсказка в предложении: <i>' + esc(mk) + '</i>' : '') + '. ' + (f || 'Правильный глагол: + <b>-ed</b>.');
}
if (wk === 'pp') return 'Нужна третья форма (V3). ' + f;
if (wk === 'base' && gk === 'ing') return 'Здесь нужна начальная форма, а не -ing.';
return 'Нужна другая форма глагола: <b>' + KIND[wk] + '</b>, а у вас — ' + KIND[gk] + '. ' + f;
}
if (/^to /.test(a) && /ing$/.test(u) && INF_V.test(pw)) return 'После <b>' + esc(pw) + '</b> идёт <b>to + глагол</b>: ' + esc(pw) + ' ' + esc(a) + '.';
if (/ing$/.test(a) && /^to /.test(u) && GERUND_V.test(pw)) return 'После <b>' + esc(pw) + '</b> глагол ставится в форму <b>-ing</b>: ' + esc(pw) + ' ' + esc(a) + '.';
if (/^(more|most) /.test(a) && /(er|est)$/.test(u)) return 'Длинные прилагательные (2+ слога, кроме -y) сравниваем через <b>more / most</b>: more interesting, the most expensive.';
if (/(er|est)$/.test(a) && /^(more|most) /.test(u)) return 'Короткие прилагательные (1 слог и 2 слога на -y) получают <b>-er / -est</b>: big → bigger, easy → easier, the cheapest.';
if (/^(better|best|worse|worst|further|farther|more|less|least)$/.test(a)) return 'Особые формы сравнения: <b>good → better → the best, bad → worse → the worst, far → further → the furthest, much/many → more → the most</b>.';
if (/^the /.test(a) && /(est|^most )/.test(a.replace(/^the /, '')) && !/^the /.test(u)) return 'С превосходной степенью нужен <b>the</b>: the biggest, the most beautiful.';
var ra = ru(a), rus = ru(u);
if (ra && rus && clean(ra) !== clean(rus)) return '<b>' + esc(u) + '</b> — «' + esc(rus) + '», а по смыслу здесь нужно <b>' + esc(a) + '</b> — «' + esc(ra) + '».';
if (ra && !rus && toks(a).length <= 3) return 'По смыслу здесь подходит <b>' + esc(a) + '</b> — «' + esc(ra) + '».';
if (u && a && lev(u, a) <= Math.max(1, Math.floor(a.length / 4))) return 'Почти! Проверьте написание: ' + spell(u, a) + '.';
return '';
}
function spell(u, a) {
var i = 0, j = 0, out = '';
var pre = 0; while (pre < u.length && pre < a.length && u[pre] === a[pre]) pre++;
var suf = 0; while (suf < u.length - pre && suf < a.length - pre && u[u.length - 1 - suf] === a[a.length - 1 - suf]) suf++;
out = esc(a.slice(0, pre)) + '<mark>' + esc(a.slice(pre, a.length - suf) || '·') + '</mark>' + esc(a.slice(a.length - suf));
return '<s>' + esc(u) + '</s> → <b>' + out + '</b>';
}
function missingRule(w, prev, sentence) {
if (/^(do|does|did)$/.test(w)) return 'Не хватает <b>' + w + '</b>: в вопросах и отрицаниях Present / Past Simple нужен вспомогательный глагол (Do you…? Did she…? I don\'t…).';
if (/^(have|has|had)$/.test(w)) return 'Не хватает <b>' + w + '</b>: перфектные времена строятся как have/has/had + V3.';
if (/^(am|is|are|was|were|be|been)$/.test(w)) return 'Не хватает глагола <b>' + w + '</b>. В английском предложении всегда есть глагол: «Я студент» — I <b>am</b> a student; длительные времена и пассив тоже строятся с be.';
if (/^(will|would)$/.test(w)) return 'Не хватает <b>' + w + '</b>: ' + (w === 'will' ? 'будущее время — will + V1.' : 'условное — would + V1.');
if (w === 'to') return 'Не хватает <b>to</b>' + (prev ? ' после <i>' + esc(prev) + '</i>' : '') + ': ' + (INF_V.test(prev) ? 'после этого глагола идёт to + глагол.' : 'здесь нужен инфинитив с to.');
if (ARTS.indexOf(w) >= 0) return 'Не хватает артикля <b>' + w + '</b>. ' + (w === 'the' ? 'The — когда понятно, о каком именно предмете речь.' : 'A/an — перед исчисляемым существительным в единственном числе, когда упоминаем впервые.');
if (PREPS.indexOf(w) >= 0) return 'Не хватает предлога <b>' + w + '</b>' + (prev ? ': <i>' + esc(prev) + ' ' + w + '</i>' : '') + '.';
if (w === 'not' || w === "n't") return 'Не хватает отрицания <b>not</b>.';
if (/^(it|there)$/.test(w)) return 'Не хватает <b>' + w + '</b>: в английском у предложения всегда есть подлежащее (It is cold. There is a cat.).';
return 'Не хватает слова <b>' + esc(w) + '</b>.';
}
function extraRule(w, prev) {
if (w === 'to' && MODALS.test(prev)) return 'После <b>' + esc(prev) + '</b> частица to не нужна: ' + esc(prev) + ' + глагол.';
if (w === 'to') return 'Лишнее <b>to</b>' + (prev ? ' после <i>' + esc(prev) + '</i>' : '') + '.';
if (ARTS.indexOf(w) >= 0) return 'Артикль <b>' + w + '</b> здесь лишний: не ставим его перед именами, множественным числом и неисчисляемыми в общем смысле, а также если уже есть my / this / some.';
if (/^(do|does|did)$/.test(w)) return 'Лишнее <b>' + w + '</b>: в утвердительных предложениях вспомогательный do/does/did не нужен (She lives…, не She does live…).';
if (/^(am|is|are|was|were)$/.test(w)) return 'Лишний глагол <b>' + w + '</b>: в Present / Past Simple be не ставят перед другим глаголом (I live, не I am live).';
if (PREPS.indexOf(w) >= 0) return 'Предлог <b>' + w + '</b> здесь лишний' + (prev ? ': <i>' + esc(prev) + '</i> + дополнение без предлога' : '') + '.';
return 'Лишнее слово <b>' + esc(w) + '</b>.';
}
function bestAnswer(user, answers) {
var u = clean(user), best = answers[0], bd = 1e9;
answers.forEach(function (a) { var d = lev(u, clean(a)); if (d < bd) { bd = d; best = a; } });
return best;
}
function explain(user, answers, ctx) {
ctx = ctx || {};
answers = (answers || []).filter(Boolean);
if (!answers.length) return null;
var a0 = bestAnswer(user, answers), a = clean(a0), u = clean(user);
var before = ctx.before || '', after = ctx.after || '', sentence = ctx.sentence || (before + ' ' + a + ' ' + after);
var parts = [];
var push = function (s) { if (s && parts.indexOf(s) < 0) parts.push(s); };
var D = wordDiff(u, a), sameBag = D.U.slice().sort().join(' ') === D.A.slice().sort().join(' ');
if (sameBag && D.U.length > 1) {
push('Все слова верные, но <b>порядок</b> другой.');
if (/^(do|does|did|is|are|am|was|were|have|has|had|can|could|will|would|should|must|may|might|what|where|when|why|who|how|which)\b/.test(a))
push('В вопросе вспомогательный глагол стоит <b>перед подлежащим</b>: <i>Where do you live? Have you ever been…? Can she swim?</i>');
else if (/\b(always|usually|often|sometimes|never|rarely|seldom|ever|just|already|still)\b/.test(a))
push('Наречия частоты (always, usually, often, never…) ставим <b>перед смысловым глаголом</b>, но <b>после be</b> и вспомогательных: <i>She always walks. She is always late. I have never been.</i>');
else push('Базовый порядок: <b>кто → что делает → что / кого → где → когда</b>: <i>I met my friend in the park yesterday.</i>');
} else {
var miss = [], extra = [];
D.ops.forEach(function (op) { if (op.a) miss = miss.concat(op.a.split(' ')); if (op.u) extra = extra.concat(op.u.split(' ')); });
var moved = miss.filter(function (w) { return extra.indexOf(w) >= 0; });
if (moved.length) {
push('Слово <b>' + esc(moved[0]) + '</b> стоит не на своём месте.');
if (/^(what|where|when|why|who|how|which|do|does|did|is|are|am|was|were|have|has|can|will|would|should)$/.test(moved[0]) || /^(what|where|when|why|who|how|which)\b/.test(a))
push('В английском вопросе вопросительное слово стоит <b>в начале</b>, а за ним — вспомогательный глагол и подлежащее: <i>Where do you live? What are you doing?</i>');
miss.filter(function (w) { return moved.indexOf(w) < 0; }).slice(0, 1).forEach(function (w) { push(missingRule(w, '', sentence)); });
}
var ops = moved.length ? [] : D.ops.slice(0, 2);
ops.forEach(function (op) {
var ou = op.u, oa = op.a;
var beforeTxt = D.A.length > 1 && D.U.length > 1 ? (op.prev || '') : before;
var r = '';
if (ou && oa) r = explainPair(ou, oa, D.A.length > 1 ? (beforeTxt ? before + ' ' + beforeTxt : before) : before, D.A.length > 1 ? (op.next || after) : after, sentence);
else if (oa && !ou) r = missingRule(oa.split(' ')[0], op.prev || prevWord(before), sentence);
else if (ou && !oa) r = extraRule(ou.split(' ')[0], op.prev || prevWord(before));
push(r);
});
}
var tA = tenseOf(a), tU = tenseOf(u), full = sentence.replace(/_{2,}/g, a);
var said = parts.join(' ');
if (tA && tA !== tU && TENSES[tA] && (!parts.length || tU) && said.indexOf(tA) < 0 && !/третья форма|Длительное время|Пассив|начальной форме|настоящее время|прошедшее время/.test(said)) {
var mk = marker(full, tA);
push('Время: <b>' + tA + '</b> (' + esc(TENSES[tA][0]) + ') — ' + TENSES[tA][1] + '.' + (mk ? ' Подсказка в предложении: <i>' + esc(mk) + '</i>.' : '') + (tU && TENSES[tU] ? ' У вас — ' + tU + '.' : ''));
}
if (!parts.length) {
var ra = ru(a);
push(ra ? 'Правильный ответ <b>' + esc(a0) + '</b> — «' + esc(ra) + '». Перечитайте предложение целиком: какое слово подходит по смыслу и по грамматике?' : 'Сравните с правильным вариантом — отличия выделены ниже.');
}
var diffHtml = D.A.map(function (w) { return D.U.indexOf(w) >= 0 ? esc(w) : '<mark>' + esc(w) + '</mark>'; }).join(' ');
return { html: parts.slice(0, 3).map(function (p) { return '<p>' + p + '</p>'; }).join(''), answer: a0, diff: diffHtml };
}
function evidence(question, scope) {
if (!scope) return '';
var qs = toks(question).filter(function (w) { return w.length > 3; });
if (qs.length < 2) return '';
var best = '', score = 0;
Array.prototype.forEach.call(scope.querySelectorAll('p, li, td, .dlg-line, blockquote'), function (el) {
if (el.closest('.mc, .ex, .why-note, .irv')) return;
((el.textContent || '').match(/[^.!?]+[.!?]*/g) || []).forEach(function (sn) {
var t = toks(sn), sc = 0;
qs.forEach(function (w) { if (t.indexOf(w) >= 0 || t.some(function (x) { return x.length > 4 && w.length > 4 && x.slice(0, 5) === w.slice(0, 5); })) sc++; });
if (sc > score && sn.length < 400) { score = sc; best = sn.trim(); }
});
});
return score >= 2 ? best : '';
}
window.irisExplain = explain;
window.irisExplainEvidence = evidence;
window.irisExplainTense = tenseOf;
})();
(function () {
'use strict';
var C = window.__irisCore;
if (!C) return;
var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var DAY = 864e5, STEPS = [0, 1, 3, 7];
var isTeacher = function () { var st = C.state(); return st.role === 'teacher' || document.body.classList.contains('teacher-access'); };
function store() {
var f = C.profile().fields, r = f['iris-rv'];
if (!r || typeof r !== 'object') r = f['iris-rv'] = { value: '', status: '', earned: false };
if (!r.items || typeof r.items !== 'object') r.items = {};
if (typeof r.mastered !== 'number') r.mastered = 0;
return r;
}
var LESSONS = null;
function lessonTitle(id) {
if (!LESSONS) { try { LESSONS = JSON.parse(($('#platform-data') || {}).textContent || '[]'); } catch (_) { LESSONS = []; } }
var list = Array.isArray(LESSONS) ? LESSONS : (LESSONS.lessons || []);
for (var i = 0; i < list.length; i++) if (list[i] && list[i].id === id) return list[i].title || '';
return '';
}
function paneOf(el) { var st = el.closest('section.step'); return st && st.parentElement && st.parentElement.parentElement; }
function stepTitle(el) {
var st = el.closest('section.step'); if (!st) return '';
var ex = el.closest('.ex, .mc'), h = null, n = ex;
while (n && n !== st) { var p = n.previousElementSibling; while (p) { if (/^H[2-4]$/.test(p.tagName)) { h = p; break; } p = p.previousElementSibling; } if (h) break; n = n.parentElement; }
return (h ? h.textContent : st.getAttribute('data-label') || '').replace(/\s+/g, ' ').trim().slice(0, 120);
}
function context(f) {
var host = f.closest('li, tr, p, td') || f.parentElement;
var before = '', after = '', seen = false, sentence = '';
var walk = function (node) {
if (node === f) { seen = true; sentence += ' ___ '; return; }
if (node.nodeType === 3) { if (seen) after += node.nodeValue; else before += node.nodeValue; sentence += node.nodeValue; return; }
if (node.nodeType !== 1) return;
if (node.matches('.why-note, .near-note, .chips, .order-words, .result, .ex-actions, .irv-added, button, .fb-inline')) return;
if (node.matches('input, select, textarea')) { sentence += ' … '; if (seen) after += ' … '; else before += ' … '; return; }
for (var c = node.firstChild; c; c = c.nextSibling) walk(c);
};
walk(host);
var clean = function (s) { return s.replace(/\s+/g, ' ').trim(); };
var b = clean(before), a = clean(after);
var cut = Math.max(b.lastIndexOf('. '), b.lastIndexOf('? '), b.lastIndexOf('! '));
if (cut > 0) b = b.slice(cut + 2);
var hint = (a.match(/^\(([^)]{1,40})\)/) || [])[1] || '';
if (hint) a = a.replace(/^\([^)]*\)\s*/, '');
return { before: b.replace(/^\d+[.)]\s*/, ''), after: a, sentence: clean(sentence).replace(/^\d+[.)]\s*/, ''), hint: hint, placeholder: f.getAttribute('placeholder') || '' };
}
function answersOf(f) { return String(f.dataset.a || '').split('|').filter(Boolean); }
function noteHtml(r, opts) {
opts = opts || {};
return '<div class="why-note" role="note"><div class="why-head">💡 Почему не так</div>' + r.html +
'<details class="why-ans"><summary>Показать правильный ответ</summary><p>✅ ' + (r.diff || esc(r.answer)) + '</p></details>' +
(opts.review === false ? '' : '<p class="why-rev">🔁 Задание добавлено в «Работу над ошибками» — повторим сегодня и через несколько дней.</p>') + '</div>';
}
function addItem(item) {
var R = store(), old = R.items[item.k];
item.added = old ? old.added : Date.now();
item.box = 0; item.due = Date.now(); item.miss = (old ? old.miss || 0 : 0) + 1;
R.items[item.k] = item;
C.save();
paintBadges();
}
function explainField(f) {
var ctx = context(f), r = window.irisExplain(f.value, answersOf(f), ctx);
return { r: r, ctx: ctx };
}
function onChecked(ex) {
if (isTeacher()) return;
$$('.why-note', ex).forEach(function (n) { n.remove(); });
var added = 0;
$$('.gap[data-a].bad', ex).forEach(function (f) {
if (f.closest('.hunt')) return;
var x = explainField(f);
if (!x.r) return;
var note = f.nextElementSibling && f.nextElementSibling.classList.contains('near-note');
var host = f.closest('li, td') || f.parentElement;
var div = document.createElement('div');
div.innerHTML = noteHtml(note ? { html: '', answer: x.r.answer, diff: x.r.diff } : x.r);
var node = div.firstChild;
if (note) node.querySelector('.why-head').remove();
node.dataset.for = f.dataset.field || f.id;
host.appendChild(node);
var pane = paneOf(f);
addItem({
k: 'f:' + (f.dataset.field || f.id), kind: f.tagName === 'SELECT' ? 'select' : 'gap', lid: pane ? pane.id : '',
q: x.ctx.sentence, hint: x.ctx.hint || (f.tagName === 'SELECT' ? '' : x.ctx.placeholder), task: stepTitle(f),
a: answersOf(f), wrong: f.value,
opts: f.tagName === 'SELECT' ? $$('option', f).map(function (o) { return o.value || o.textContent; }).filter(Boolean) : null,
words: (function () { var ow = (f.closest('li') || f.parentElement).querySelector('.order-words'); return ow ? String(ow.dataset.words || '').split('|') : null; })()
});
added++;
});
paintAdded(ex, added);
}
function paintAdded(ex, n) {
var bar = $('.ex-actions', ex) || ex, old = $('.irv-added', ex);
if (old) old.remove();
if (!n) return;
bar.insertAdjacentHTML('afterend', '<div class="irv-added">🔁 В «Работу над ошибками» добавлено: <b>' + n + '</b>. <button type="button" class="ui-btn small soft irv-now">Повторить сейчас</button></div>');
}
function onChoice(mc) {
if (isTeacher()) return;
setTimeout(function () {
var bads = $$('.opt.bad', mc);
var old = $('.why-note', mc);
if (!bads.length) { if (old && $('.opt.ok', mc)) old.remove(); return; }
if (old) return;
var okBtn = $('.opt[data-ok]', mc), chosen = bads[bads.length - 1];
if (!okBtn) return;
var q = ($('.q', mc) || {}).textContent || '', opts = $$('.opt', mc).map(function (b) { return b.textContent.trim(); });
var okText = okBtn.textContent.trim(), bad = chosen.textContent.trim(), html = '';
if (/^(true|false|верно|неверно|yes|no|t|f|not given)$/i.test(okText)) {
var step = mc.closest('section.step'), ev = window.irisExplainEvidence(q.replace(/^\d+\.\s*/, ''), step);
html = ev ? '<p>📖 Найдите это место в тексте: <i>«' + esc(ev) + '»</i></p>' : '<p>Перечитайте текст ещё раз — ответ там есть.</p>';
} else {
var qq = q.replace(/^\d+\.\s*/, ''), parts = qq.split(/_{2,}|…{1,}|\.{3,}/);
var r = window.irisExplain(bad, [okText], { before: parts[0] || '', after: parts[1] || '', sentence: qq });
html = r ? r.html : '';
}
var r2 = { html: html, answer: okText, diff: esc(okText) };
mc.insertAdjacentHTML('beforeend', noteHtml(r2));
var pane = paneOf(mc);
addItem({ k: 'c:' + (mc.dataset.choice || ''), kind: 'mc', lid: pane ? pane.id : '', q: q.replace(/^\d+\.\s*/, ''), task: stepTitle(mc), a: [okText], opts: opts, wrong: bad, ctxText: html });
}, 30);
}
document.addEventListener('click', function (e) {
var t = e.target;
if (!t || !t.closest) return;
if (t.closest('.irv-now')) { openReview(); return; }
var btn = t.closest('.ex .check');
if (btn) { var ex = btn.closest('.ex'); setTimeout(function () { onChecked(ex); }, 40); return; }
var opt = t.closest('.mc .opt');
if (opt && opt.closest('.mc').dataset.choice) onChoice(opt.closest('.mc'));
});
document.addEventListener('input', function (e) {
var f = e.target;
if (!f || !f.matches || !f.matches('.gap[data-a]')) return;
var host = f.closest('li, td') || f.parentElement;
$$('.why-note', host).forEach(function (n) { if (n.dataset.for === (f.dataset.field || f.id)) n.remove(); });
}, true);
function dueList() {
var R = store(), now = Date.now();
return Object.keys(R.items).map(function (k) { return R.items[k]; }).filter(function (x) { return x && x.due <= now; }).sort(function (a, b) { return a.due - b.due; });
}
var session = null;
function openReview(keys) {
var list = dueList();
if (keys) list = list.filter(function (x) { return keys.indexOf(x.k) >= 0; });
list = list.slice(0, 12);
session = { list: list, i: 0, ok: 0, retried: {} };
var box = $('#iris-review');
if (box) box.dataset.done = '';
if (!box) {
box = document.createElement('div');
box.id = 'iris-review';
box.className = 'irv';
box.setAttribute('role', 'dialog');
box.setAttribute('aria-modal', 'true');
box.setAttribute('aria-label', 'Работа над ошибками');
document.body.appendChild(box);
box.addEventListener('click', onReviewClick);
box.addEventListener('submit', function (e) { e.preventDefault(); if (box.dataset.done === '1') { box.dataset.done = ''; session.i++; paintCard(); } else checkCurrent(); });
document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden) closeReview(); });
}
box.hidden = false;
document.body.classList.add('irv-open');
paintCard();
}
function closeReview() { var b = $('#iris-review'); if (b) b.hidden = true; document.body.classList.remove('irv-open'); paintBadges(); }
function shell(inner) {
var s = session, n = s.list.length;
return '<div class="irv-card"><div class="irv-top"><div><div class="kicker">ПОВТОРЕНИЕ</div><h2>🔁 Работа над ошибками</h2></div><button type="button" class="icon-btn irv-close" aria-label="Закрыть">✕</button></div>' +
(n ? '<div class="irv-bar"><span style="width:' + Math.round(Math.min(s.i, n) / n * 100) + '%"></span></div>' : '') + inner + '</div>';
}
function promptHtml(it) {
var q = esc(it.q || ''), opts = function (list) { return '<div class="irv-opts">' + list.map(function (o) { return '<button type="button" class="opt irv-opt">' + esc(o) + '</button>'; }).join('') + '</div>'; };
var words = it.words ? '<p class="irv-hint">Слова: ' + it.words.map(function (w) { return '<span class="irv-chip">' + esc(w) + '</span>'; }).join(' ') + '</p>' : '';
if (it.kind === 'gap') {
var input = '<input class="field irv-in" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Ваш ответ" placeholder="' + esc(it.hint || 'Ваш ответ') + '">';
var inline = (it.a[0] || '').split(' ').length <= 3 && (q.match(/___/g) || []).length === 1 && !/^\s*___\s*$/.test(q);
var body = inline ? '<p class="irv-q">' + q.replace('___', input) + '</p>' : '<p class="irv-q">' + q.replace(/\s*___\s*$/, '').replace(/^\s*___\s*/, '') + '</p>' + input;
return '<form class="irv-form">' + body + words + '</form>';
}
if (it.kind === 'select') return '<p class="irv-q">' + q.replace('___', '<span class="irv-blank">____</span>') + '</p>' + opts(shuffle(it.opts || []));
return '<p class="irv-q">' + q + '</p>' + opts(it.opts || []);
}
function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
function paintCard() {
var box = $('#iris-review'), s = session;
if (!s.list.length) {
var R = store(), all = Object.keys(R.items).length;
var next = Object.keys(R.items).map(function (k) { return R.items[k].due; }).sort()[0];
box.innerHTML = shell('<div class="irv-empty"><div class="irv-big">🌿</div><h3>На сегодня всё повторено</h3><p>' + (all ? 'В очереди: ' + all + '. Следующее повторение — ' + when(next) + '.' : 'Ошибок пока нет. Когда в задании что-то не получится, оно появится здесь.') + '</p>' + (R.mastered ? '<p>Усвоено заданий: <b>' + R.mastered + '</b> 🎉</p>' : '') + '<button type="button" class="ui-btn irv-close">Готово</button></div>');
return;
}
if (s.i >= s.list.length) {
box.innerHTML = shell('<div class="irv-empty"><div class="irv-big">' + (s.ok === s.list.length ? '🏆' : '💪') + '</div><h3>Верно: ' + s.ok + ' из ' + s.list.length + '</h3><p>Задания вернутся через 1, 3 и 7 дней — так правило запомнится надолго. После трёх верных ответов подряд задание уходит из списка.</p><button type="button" class="ui-btn irv-close">Готово</button></div>');
try { C.save(); } catch (_) { }
paintBadges();
return;
}
var it = s.list[s.i];
var title = lessonTitle(it.lid);
box.innerHTML = shell('<div class="irv-meta">' + (s.i + 1) + ' из ' + s.list.length + (title ? ' · ' + esc(title) : '') + '</div>' + (it.task ? '<div class="irv-task">' + esc(it.task) + '</div>' : '') +
'<div class="irv-body">' + promptHtml(it) + '</div><div class="irv-fb" aria-live="polite"></div>' +
'<div class="irv-actions">' + (it.kind === 'gap' ? '<button type="button" class="ui-btn irv-check">Проверить</button>' : '') + '<button type="button" class="ui-link irv-skip">Пропустить</button></div>' +
(it.wrong ? '<p class="irv-was">В прошлый раз: <s>' + esc(it.wrong) + '</s></p>' : ''));
var inp = $('.irv-in', box);
if (inp) setTimeout(function () { try { inp.focus(); } catch (_) { } }, 50);
}
function when(t) {
if (!t) return 'позже';
var d = Math.round((t - Date.now()) / DAY);
return d <= 0 ? 'сегодня' : d === 1 ? 'завтра' : 'через ' + d + ' ' + (d < 5 ? 'дня' : 'дней');
}
function grade(it, value, okFlag) {
var R = store(), cur = R.items[it.k];
if (!cur) return;
if (okFlag) {
cur.box = (cur.box || 0) + 1;
if (cur.box >= STEPS.length) { delete R.items[it.k]; R.mastered++; }
else cur.due = Date.now() + STEPS[cur.box] * DAY - 36e5;
} else {
cur.box = 0; cur.wrong = value; cur.miss = (cur.miss || 0) + 1;
cur.due = Date.now() + (session.retried[it.k] ? DAY - 36e5 : 0);
if (!session.retried[it.k]) { session.retried[it.k] = 1; session.list.push(cur); }
}
C.save();
}
function checkCurrent(choice) {
var box = $('#iris-review'), it = session.list[session.i];
if (!it || box.dataset.done === '1') return;
var value = choice != null ? choice : (($('.irv-in', box) || {}).value || '');
if (!String(value).trim()) { var i0 = $('.irv-in', box); if (i0) i0.focus(); return; }
var n = C.norm, ok = it.a.some(function (a) { return n(a) === n(value); });
box.dataset.done = '1';
grade(it, value, ok);
if (ok) session.ok++;
var fb = $('.irv-fb', box), html;
if (ok) html = '<div class="irv-ok">✅ Верно!' + (store().items[it.k] ? ' Повторим ' + when(store().items[it.k].due) + '.' : ' Задание усвоено 🎉') + '</div>';
else {
var r = it.kind === 'mc' && it.ctxText ? { html: it.ctxText, diff: esc(it.a[0]) } : window.irisExplain(value, it.a, { sentence: it.q, before: (it.q || '').split('___')[0] || '', after: (it.q || '').split('___')[1] || '' });
html = '<div class="why-note"><div class="why-head">💡 Почему не так</div>' + (r ? r.html : '') + '<p>✅ Правильно: ' + (r && r.diff ? r.diff : esc(it.a[0])) + '</p>' + (session.retried[it.k] === 1 && session.list.indexOf(it, session.i + 1) > 0 ? '<p class="why-rev">Вернёмся к этому заданию в конце.</p>' : '') + '</div>';
}
fb.innerHTML = html;
$$('.irv-opt', box).forEach(function (b) { b.disabled = true; if (it.a.some(function (a) { return n(a) === n(b.textContent); })) b.classList.add('ok'); else if (n(b.textContent) === n(value)) b.classList.add('bad'); });
var inp = $('.irv-in', box); if (inp) { inp.readOnly = true; inp.classList.add(ok ? 'ok' : 'bad'); }
var acts = $('.irv-actions', box);
acts.innerHTML = '<button type="button" class="ui-btn irv-next">' + (session.i + 1 < session.list.length ? 'Дальше →' : 'Завершить') + '</button>';
setTimeout(function () { var b = $('.irv-next', box); if (b) b.focus(); }, 30);
}
function onReviewClick(e) {
var t = e.target, box = $('#iris-review');
if (t === box || t.closest('.irv-close')) { closeReview(); return; }
if (t.closest('.irv-check')) { checkCurrent(); return; }
var o = t.closest('.irv-opt');
if (o && !o.disabled) { checkCurrent(o.textContent.trim()); return; }
if (t.closest('.irv-skip') || t.closest('.irv-next')) { box.dataset.done = ''; session.i++; paintCard(); return; }
}
function dueCount() { return dueList().length; }
function totalCount() { return Object.keys(store().items).length; }
function paintBadges() {
var n = dueCount();
$$('.irv-count').forEach(function (el) { el.textContent = String(n); });
$$('.irv-home').forEach(function (el) { el.classList.toggle('has-due', n > 0); });
if (window.irisPaintMe) try { window.irisPaintMe(); } catch (_) { }
}
window.irisReview = { open: openReview, due: dueCount, total: totalCount, paint: paintBadges };
})();
(function () {
'use strict';
var C = window.__irisCore;
if (!C) return;
var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var P = {};
try { P = JSON.parse(($('#iris-packs') || {}).textContent || '{}'); } catch (_) { }
if (!P.areas) return;
var GOALS = P.goals, AREAS = P.areas, PACKS = P.packs;
var goalById = function (id) { for (var i = 0; i < GOALS.length; i++) if (GOALS[i][0] === id) return GOALS[i]; return null; };
var isTeacher = function () { var st = C.state(); return st.role === 'teacher' || document.body.classList.contains('teacher-access'); };
var isStudent = function () { var st = C.state(); return !isTeacher() && st.profile && st.profile !== 'teacher'; };
var speak = function (t) { if (window.irisSpeak) window.irisSpeak(t); };
var ipa = function (t) { return window.irisIpa ? window.irisIpa(t) : ''; };
function goal() { var f = C.profile().fields['iris-goal']; return f && f.goal && typeof f.goal === 'object' ? f.goal : null; }
function areaFor(g) {
if (!g) return '';
if (g.area && AREAS[g.area]) return g.area;
var t = String(g.text || '').toLowerCase();
var best = '';
Object.keys(AREAS).forEach(function (k) {
var a = AREAS[k];
if (best || !a[3] || (g.g && a[0] !== g.g && !(g.g === 'study' || g.g === 'work'))) return;
if (new RegExp(a[3]).test(t) && (!g.g || a[0] === g.g)) best = k;
});
if (!best) Object.keys(AREAS).forEach(function (k) { if (!best && AREAS[k][3] && new RegExp(AREAS[k][3]).test(t)) best = k; });
return best || ({ study: 'school', work: 'office', travel: 'travel', exam: 'exam', move: 'move', talk: 'talk' }[g.g] || 'talk');
}
function goalLabel(g) {
if (!g) return '';
var G = goalById(g.g), a = AREAS[areaFor(g)];
var s = (G ? G[1] + ' ' + G[2] : '') + (a && (g.g === 'study' || g.g === 'work') ? ' · ' + a[2] : '');
return s;
}
function goalText(g) { return g ? goalLabel(g) + (g.text ? ' — «' + g.text + '»' : '') : ''; }
function injectFields() {
$$('main > section.step:last-of-type').forEach(function (sec) {
if ($('.iris-goal-in', sec)) return;
var inp = document.createElement('input');
inp.type = 'hidden';
inp.className = 'iris-goal-in';
inp.setAttribute('data-field', 'iris-goal');
inp.setAttribute('aria-label', '🎯 Цель ученика');
inp.setAttribute('placeholder', '🎯 Цель ученика');
sec.appendChild(inp);
});
}
function saveGoal(g) {
var p = C.profile();
g.at = Date.now();
p.fields['iris-goal'] = { value: goalText(g), status: '', attempted: false, revealed: false, earned: false, goal: g };
C.save();
paintMe();
}
function modal(id, html) {
var m = $('#' + id);
if (!m) {
m = document.createElement('div');
m.id = id;
m.className = 'irv iris-modal';
m.setAttribute('role', 'dialog');
m.setAttribute('aria-modal', 'true');
document.body.appendChild(m);
m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.irv-close')) close(id); });
}
m.innerHTML = '<div class="irv-card">' + html + '</div>';
m.hidden = false;
document.body.classList.add('irv-open');
return m;
}
function close(id) { var m = $('#' + id); if (m) m.hidden = true; if (!$$('.irv').some(function (x) { return !x.hidden; })) document.body.classList.remove('irv-open'); }
var draft = {};
function openGoal(step) {
var g = goal() || {};
if (!step) draft = { g: g.g || '', area: g.area || '', text: g.text || '' };
step = step || 1;
var top = '<div class="irv-top"><div><div class="kicker">МОЯ ЦЕЛЬ · ШАГ ' + step + ' ИЗ ' + (draft.g === 'study' || draft.g === 'work' ? 3 : 2) + '</div><h2>🎯 ' + (step === 1 ? 'Для чего вам английский?' : step === 2 ? (draft.g === 'study' ? 'Что вы изучаете?' : 'Чем вы занимаетесь?') : 'Пара слов о вашей цели') + '</h2></div><button type="button" class="icon-btn irv-close" aria-label="Закрыть">✕</button></div>';
var body = '';
if (step === 1) {
body = '<p class="irv-sub">Подберу слова и примеры под вашу цель. Поменять можно в любой момент.</p><div class="goal-grid">' + GOALS.map(function (x) {
return '<button type="button" class="goal-btn' + (draft.g === x[0] ? ' on' : '') + '" data-goal="' + x[0] + '"><span class="goal-emo">' + x[1] + '</span><b>' + esc(x[2]) + '</b><small>' + esc(x[3]) + '</small></button>';
}).join('') + '</div>';
} else if (step === 2) {
body = '<div class="goal-grid areas">' + Object.keys(AREAS).filter(function (k) { return AREAS[k][0] === draft.g; }).map(function (k) {
var a = AREAS[k];
return '<button type="button" class="goal-btn small' + (draft.area === k ? ' on' : '') + '" data-area="' + k + '"><span class="goal-emo">' + a[1] + '</span><b>' + esc(a[2]) + '</b></button>';
}).join('') + '<button type="button" class="goal-btn small' + (draft.area === 'other' ? ' on' : '') + '" data-area="other"><span class="goal-emo">✍️</span><b>Другое</b></button></div>';
} else {
body = '<p class="irv-sub">Напишите своими словами — преподаватель увидит и подберёт материалы.</p><textarea class="field goal-text" maxlength="300" rows="3" placeholder="' + esc(draft.g === 'work' ? 'Например: провожу конные туры, хочу общаться с иностранными гостями' : draft.g === 'study' ? 'Например: учусь на химика, читаю статьи на английском' : 'Например: хочу свободно говорить в поездках') + '">' + esc(draft.text || '') + '</textarea>' +
'<div class="irv-actions"><button type="button" class="ui-btn goal-save">Сохранить и открыть мои слова</button></div>';
}
var back = step > 1 ? '<button type="button" class="ui-link goal-back">← Назад</button>' : '<button type="button" class="ui-link goal-later">Позже</button>';
var m = modal('iris-goal', top + body + '<div class="goal-foot">' + back + '</div>');
m.dataset.step = String(step);
if (!m._wired) {
m._wired = true;
m.addEventListener('click', function (e) {
var t = e.target, st = Number(m.dataset.step);
var gb = t.closest('[data-goal]'), ab = t.closest('[data-area]');
if (gb) { draft.g = gb.dataset.goal; if (AREAS[draft.area] && AREAS[draft.area][0] !== draft.g) draft.area = ''; openGoal(draft.g === 'study' || draft.g === 'work' ? 2 : 3); return; }
if (ab) { draft.area = ab.dataset.area; openGoal(3); return; }
if (t.closest('.goal-back')) { openGoal(st === 3 && (draft.g === 'study' || draft.g === 'work') ? 2 : 1); return; }
if (t.closest('.goal-later')) { try { localStorage.setItem('iris-goal-later:' + C.state().profile, String(Date.now())); } catch (_) { } close('iris-goal'); return; }
if (t.closest('.goal-save')) {
var txt = (($('.goal-text', m) || {}).value || '').trim().slice(0, 300);
var g = { g: draft.g, area: draft.area && draft.area !== 'other' ? draft.area : '', text: txt };
g.area = areaFor(g);
saveGoal(g);
close('iris-goal');
openPack(g.area);
}
});
}
}
function packProgress(area) {
var f = C.profile().fields, rec = f['iris-packs'];
if (!rec || typeof rec !== 'object' || !rec.p) rec = f['iris-packs'] = { value: '', status: '', earned: false, p: {} };
if (!rec.p[area]) rec.p[area] = {};
return rec.p[area];
}
function known(area) { var pr = packProgress(area); return (PACKS[area] || []).filter(function (w) { return (pr[w.en] || 0) >= 2; }).length; }
function inDict(en) { return (C.profile().words || []).some(function (w) { return String(w.en).toLowerCase() === en.toLowerCase(); }); }
var packArea = '';
function openPack(area, tab) {
area = area || areaFor(goal()) || 'talk';
packArea = area;
var a = AREAS[area], list = PACKS[area] || [], pr = packProgress(area);
var others = '<select class="field pack-switch" aria-label="Другая сфера">' + GOALS.map(function (G) {
var ks = Object.keys(AREAS).filter(function (k) { return AREAS[k][0] === G[0]; });
return '<optgroup label="' + esc(G[2]) + '">' + ks.map(function (k) { return '<option value="' + k + '"' + (k === area ? ' selected' : '') + '>' + AREAS[k][1] + ' ' + esc(AREAS[k][2]) + '</option>'; }).join('') + '</optgroup>';
}).join('') + '</select>';
var top = '<div class="irv-top"><div><div class="kicker">СЛОВА ДЛЯ МОЕЙ ЦЕЛИ</div><h2>' + a[1] + ' ' + esc(a[2]) + '</h2></div><button type="button" class="icon-btn irv-close" aria-label="Закрыть">✕</button></div>' +
'<div class="pack-tools">' + others + '<span class="pack-known">Выучено: <b>' + known(area) + '</b> из ' + list.length + '</span></div>' +
'<div class="pack-tabs" role="tablist"><button type="button" role="tab" class="pack-tab' + (tab !== 'train' ? ' on' : '') + '" data-tab="list">📖 Слова</button><button type="button" role="tab" class="pack-tab' + (tab === 'train' ? ' on' : '') + '" data-tab="train">🎯 Тренировка</button></div>';
var body;
if (tab === 'train') body = '<div class="pack-train"></div>';
else body = '<ul class="pack-list">' + list.map(function (w, i) {
var lvl = pr[w.en] || 0, tr = ipa(w.en);
return '<li class="pack-row' + (lvl >= 2 ? ' known' : '') + '"><button type="button" class="icon-btn pack-say" data-i="' + i + '" aria-label="Послушать ' + esc(w.en) + '">🔊</button>' +
'<div class="pack-main"><div><b class="pack-en">' + esc(w.en) + '</b>' + (tr ? ' <span class="ipa">' + esc(tr) + '</span>' : '') + ' — <span class="pack-ru">' + esc(w.ru) + '</span></div>' +
'<div class="pack-ex"><button type="button" class="ui-link pack-say-ex" data-i="' + i + '" aria-label="Послушать пример">▶</button> ' + esc(w.ex) + '</div></div>' +
'<button type="button" class="ui-btn small soft pack-add" data-i="' + i + '"' + (inDict(w.en) ? ' disabled' : '') + '>' + (inDict(w.en) ? '✓ В словаре' : '+ В словарь') + '</button></li>';
}).join('') + '</ul>';
var m = modal('iris-pack', top + body);
if (!m._wired) {
m._wired = true;
m.addEventListener('click', function (e) {
var t = e.target, L = PACKS[packArea] || [];
var b;
if ((b = t.closest('.pack-say'))) { speak(L[b.dataset.i].en); return; }
if ((b = t.closest('.pack-say-ex'))) { speak(L[b.dataset.i].ex); return; }
if ((b = t.closest('.pack-add'))) {
var w = L[b.dataset.i];
try { C.addWord(w.en, w.ru, w.ex, 'Мои слова · ' + AREAS[packArea][2]); } catch (_) { }
b.disabled = true; b.textContent = '✓ В словаре';
return;
}
if ((b = t.closest('.pack-tab'))) { openPack(packArea, b.dataset.tab); return; }
if ((b = t.closest('.pt-opt'))) { answer(b); return; }
if (t.closest('.pt-next')) { trainStep(); return; }
if (t.closest('.pt-replay')) { speak(train.cur.en); return; }
if (t.closest('.pt-again')) { openPack(packArea, 'train'); return; }
});
m.addEventListener('change', function (e) { if (e.target.closest('.pack-switch')) openPack(e.target.value); });
}
if (tab === 'train') startTrain();
}
var train = null;
function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
function startTrain() {
var L = PACKS[packArea] || [], pr = packProgress(packArea);
var order = L.slice().sort(function (x, y) { return (pr[x.en] || 0) - (pr[y.en] || 0) + (Math.random() - 0.5); }).slice(0, 10);
train = { list: shuffle(order), i: 0, ok: 0 };
trainStep();
}
function trainStep() {
var box = $('#iris-pack .pack-train'), L = PACKS[packArea] || [];
if (!box) return;
if (train.i >= train.list.length) {
box.innerHTML = '<div class="irv-empty"><div class="irv-big">' + (train.ok >= 8 ? '🏆' : '💪') + '</div><h3>Верно: ' + train.ok + ' из ' + train.list.length + '</h3><p>Слово считается выученным после двух верных ответов.</p><button type="button" class="ui-btn pt-again">Ещё раз</button></div>';
var k = $('#iris-pack .pack-known b'); if (k) k.textContent = String(known(packArea));
paintMe();
return;
}
var w = train.list[train.i], listen = train.i % 2 === 1;
train.cur = w; train.listen = listen;
var wrong = shuffle(L.filter(function (x) { return x.en !== w.en; })).slice(0, 3);
var opts = shuffle([w].concat(wrong));
box.innerHTML = '<div class="irv-meta">' + (train.i + 1) + ' из ' + train.list.length + '</div>' +
(listen ? '<p class="irv-q">🎧 Что прозвучало? <button type="button" class="ui-btn small soft pt-replay">🔊 Ещё раз</button></p>' : '<p class="irv-q">Что значит <b>' + esc(w.en) + '</b>' + (ipa(w.en) ? ' <span class="ipa">' + esc(ipa(w.en)) + '</span>' : '') + '?</p>') +
'<div class="irv-opts">' + opts.map(function (o) { return '<button type="button" class="opt pt-opt" data-en="' + esc(o.en) + '">' + esc(listen ? o.en : o.ru) + '</button>'; }).join('') + '</div><div class="irv-fb" aria-live="polite"></div>';
if (listen) speak(w.en);
}
function answer(b) {
var box = $('#iris-pack .pack-train'), w = train.cur;
if (!box || box.dataset.lock === String(train.i)) return;
box.dataset.lock = String(train.i);
var ok = b.dataset.en === w.en, pr = packProgress(packArea);
pr[w.en] = Math.max(0, (pr[w.en] || 0) + (ok ? 1 : -1));
if (ok) train.ok++;
C.save();
$$('.pt-opt', box).forEach(function (x) { x.disabled = true; if (x.dataset.en === w.en) x.classList.add('ok'); else if (x === b) x.classList.add('bad'); });
$('.irv-fb', box).innerHTML = (ok ? '<div class="irv-ok">✅ Верно!</div>' : '<div class="why-note"><p>✅ <b>' + esc(w.en) + '</b> — ' + esc(w.ru) + '</p></div>') +
'<p class="pack-ex">' + esc(w.ex) + '</p><div class="irv-actions"><button type="button" class="ui-btn pt-next">Дальше →</button></div>';
if (!train.listen || !ok) speak(w.en);
train.i++;
}
function todayISO() { var d = new Date(); return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
function dailyTiles() {
var data = [];
try { data = JSON.parse(($('#platform-data') || {}).textContent || '[]'); } catch (_) { }
var me = C.state().profile, today = todayISO(), out = [];
data.forEach(function (d) {
if (d.owner !== me || !d.daily || !Array.isArray(d.daily.days)) return;
var days = d.daily.days, n = days.filter(function (x) { return x <= today; }).length, pre = String(d.hwSection || '').replace(/-hw-prep$/, '');
if (today > days[days.length - 1]) return;
var sid = n ? pre + '-hw-day' + n : d.hwSection, sec = (d.sections || []).filter(function (x) { return x.id === sid; })[0];
out.push('<button type="button" class="me-tile me-daily has-due" data-go="' + esc(sid) + '"><span class="me-emo">📅</span><span><b>' +
(n ? 'Сегодня: день ' + n + ' из ' + days.length : 'Скоро старт: ' + esc(d.title)) + '</b><small>' + esc(n ? (sec ? sec.label.replace(/^Day \d+ · /, '') : d.title) + ' · ' + d.title : 'первый день откроется ' + days[0].split('-').reverse().slice(0, 2).join('.')) + '</small></span></button>');
});
return out.join('');
}
function paintMe() {
var home = $('#screen-home');
if (!home || !isStudent()) { var o = $('#iris-me'); if (o) o.remove(); return; }
var intro = $('.home-intro', home);
if (!intro) return;
var box = $('#iris-me', home), anchor = $('.hw-home', home) || intro;
if (!box) { box = document.createElement('section'); box.id = 'iris-me'; box.className = 'panel iris-me'; }
if (anchor.nextElementSibling !== box) anchor.insertAdjacentElement('afterend', box); // после домашки: она важнее
var g = goal(), area = g ? areaFor(g) : '', a = AREAS[area];
var rv = window.irisReview, due = rv ? rv.due() : 0, total = rv ? rv.total() : 0;
box.innerHTML = '<div class="me-row"><div><div class="kicker">МОЯ ЦЕЛЬ</div><b>' + (g ? esc(goalLabel(g)) : 'Расскажите, для чего вам английский') + '</b>' + (g && g.text ? '<div class="me-sub">' + esc(g.text) + '</div>' : '') + '</div><button type="button" class="ui-btn small ' + (g ? 'soft' : '') + ' me-goal">' + (g ? 'Изменить' : '🎯 Выбрать цель') + '</button></div>' +
'<div class="me-tiles">' + dailyTiles() +
(a ? '<button type="button" class="me-tile me-pack"><span class="me-emo">' + a[1] + '</span><span><b>Слова: ' + esc(a[2]) + '</b><small>выучено ' + known(area) + ' из ' + (PACKS[area] || []).length + ' · с транскрипцией и озвучкой</small></span></button>' : '') +
'<button type="button" class="me-tile irv-home' + (due ? ' has-due' : '') + '"><span class="me-emo">🔁</span><span><b>Работа над ошибками' + (due ? ' · <span class="irv-count">' + due + '</span>' : '') + '</b><small>' + (due ? 'задания на сегодня — 3–5 минут' : total ? 'на сегодня всё, в очереди ' + total : 'ошибки из домашки появятся здесь') + '</small></span></button>' +
'</div>';
}
window.irisPaintMe = paintMe;
document.addEventListener('click', function (e) {
var t = e.target;
if (!t || !t.closest) return;
var go = t.closest('.me-daily');
if (go) { location.hash = go.getAttribute('data-go'); return; }
if (t.closest('.me-goal')) openGoal();
else if (t.closest('.me-pack')) openPack();
else if (t.closest('.irv-home') && window.irisReview) window.irisReview.open();
});
function maybeAsk() {
if (!isStudent() || goal()) return;
var home = $('#screen-home');
if (!home || home.hidden) return;
var later = 0;
try { later = Number(localStorage.getItem('iris-goal-later:' + C.state().profile)) || 0; } catch (_) { }
if (Date.now() - later < 3 * 864e5) return;
if ($$('.irv').some(function (x) { return !x.hidden; })) return;
openGoal();
}
function tick() {
try { injectFields(); } catch (_) { }
try { paintMe(); } catch (_) { }
}
var obs = new MutationObserver(function () {
var h = $('#screen-home'), me = h && $('#iris-me', h), hw = h && $('.hw-home', h);
if (h && $('.home-intro', h) && (!me || (hw && hw.nextElementSibling !== me))) tick();
});
function boot() {
var h = $('#screen-home');
if (h) obs.observe(h, { childList: true });
tick();
setTimeout(maybeAsk, 1800);
window.addEventListener('hashchange', function () { setTimeout(tick, 60); });
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
window.irisGoal = { open: openGoal, pack: openPack, label: function () { return goalText(goal()); } };
})();
(function () {
'use strict';
var T = null;
function table() {
if (T) return T;
try { T = JSON.parse((document.getElementById('ipa-data') || {}).textContent || '{}'); } catch (_) { T = {}; }
return T;
}
function one(w) {
var t = table();
w = w.toLowerCase().replace(/[’‘`]/g, "'");
if (t[w]) return t[w];
var b = w.replace(/'s$/, '');
if (b !== w && t[b]) return t[b] + 'z';
return '';
}
function ipa(text) {
var s = String(text || '').trim();
if (!s || s.length > 60 || /[а-яё]/i.test(s)) return '';
var t = table(), k = s.toLowerCase().replace(/[’‘`]/g, "'").replace(/[.!?,;:"«»()]+/g, ' ').replace(/\s+/g, ' ').trim();
if (!k) return '';
if (t[k]) return '/' + t[k] + '/';
var words = k.split(' ');
if (words.length > 6) return '';
var out = [];
for (var i = 0; i < words.length; i++) {
var w = words[i];
if (/^(sb|sth|smb|smth|\.\.\.|…|-|—)$/.test(w)) continue;
var p = one(w);
if (!p) return '';
if (words.length > 1 && /^(a|an|the|to|of|for|and|or|at|in|on)$/.test(w)) p = { a: 'ə', an: 'ən', the: 'ðə', to: 'tə', of: 'əv', for: 'fə', and: 'ənd', or: 'ɔː', at: 'ət', 'in': 'ɪn', on: 'ɒn' }[w];
out.push(p);
}
return out.length ? '/' + out.join(' ') + '/' : '';
}
window.irisIpa = ipa;
function tag(el, text, cls) {
if (!el || el.getAttribute('data-ipa') != null) return;
el.setAttribute('data-ipa', '');
var p = ipa(text);
if (!p) return;
var span = document.createElement('span');
span.className = 'ipa' + (cls ? ' ' + cls : '');
span.textContent = p;
span.setAttribute('aria-label', 'Транскрипция ' + p);
el.insertAdjacentElement('afterend', span);
}
function scan() {
queued = false;
Array.prototype.forEach.call(document.querySelectorAll('.word-en:not([data-ipa])'), function (el) { tag(el, el.textContent); });
Array.prototype.forEach.call(document.querySelectorAll('#translation-popup .translation-top strong:not([data-ipa])'), function (el) { tag(el, el.textContent); });
Array.prototype.forEach.call(document.querySelectorAll('.flip-front:not([data-ipa])'), function (el) {
if (el.getAttribute('data-ipa') != null) return;
el.setAttribute('data-ipa', '');
var p = ipa(el.textContent);
if (p) el.insertAdjacentHTML('beforeend', '<span class="ipa ipa-card">' + p.replace(/[<&]/g, '') + '</span>');
});
}
var queued = false;
var obs = new MutationObserver(function () { if (!queued) { queued = true; (window.requestAnimationFrame || setTimeout)(scan); } });
function boot() { obs.observe(document.body, { childList: true, subtree: true }); scan(); }
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
(function () {
'use strict';
try {
if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost')) {
var reg = function () { navigator.serviceWorker.register('sw.js').catch(function () { }); };
if (document.readyState === 'complete') reg(); else window.addEventListener('load', reg); // код может загрузиться уже после load
}
} catch (_) { }
var bar = null;
function show(on) {
if (!bar) {
bar = document.createElement('div');
bar.className = 'iris-offline';
bar.setAttribute('role', 'status');
document.body.appendChild(bar);
}
bar.textContent = on ? '📶 Нет связи — можно заниматься дальше, ответы сохраняются и уйдут сами' : '✅ Связь вернулась — отправляем ответы';
bar.hidden = false;
clearTimeout(bar._t);
if (!on) bar._t = setTimeout(function () { bar.hidden = true; }, 3500);
}
window.addEventListener('offline', function () { show(true); });
window.addEventListener('online', function () {
show(false);
setTimeout(function () {
try { if (window.__irisResync) window.__irisResync(); } catch (_) { }
try { if (window.irisProgressSync) window.irisProgressSync(); } catch (_) { }
}, 1500);
});
if (navigator.onLine === false) show(true);
})();
(function () {
'use strict';
var $ = function (s, r) { return (r || document).querySelector(s); };
var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var A = null;
try { A = JSON.parse(($('#iris-advent') || {}).textContent || 'null'); } catch (_) { }
if (!A || !A.days) return;
var C = window.__irisCore || null;
var ORN = {
stars: '<path class="f" d="M27 3c.8 6.5 2.2 9.4 9.5 10.5C29.2 14.6 27.8 17.5 27 24c-.8-6.5-2.2-9.4-9.5-10.5C24.8 12.4 26.2 9.5 27 3z"/><path class="f" d="M11 18c.5 4.3 1.4 6.2 6.2 7-4.8.8-5.7 2.7-6.2 7-.5-4.3-1.4-6.2-6.2-7 4.8-.8 5.7-2.7 6.2-7z"/><path class="f" d="M29 28c.4 3.2 1.1 4.6 4.6 5.2-3.5.6-4.2 2-4.6 5.2-.4-3.2-1.1-4.6-4.6-5.2 3.5-.6 4.2-2 4.6-5.2z"/>',
holly: '<path d="M20 21c-3-6-9-9-16-7 2.5 1.5 2.5 4 1.5 5.5 3 .2 4.5 2.6 3.6 5 3.4-1.8 7.5-2.5 10.9-3.5z"/><path d="M20 21c3-6 9-9 16-7-2.5 1.5-2.5 4-1.5 5.5-3 .2-4.5 2.6-3.6 5-3.4-1.8-7.5-2.5-10.9-3.5z"/><path d="M8 16.5c4 1 8 2.6 12 4.5M32 16.5c-4 1-8 2.6-12 4.5"/><circle class="f" cx="17.5" cy="25" r="2.6"/><circle class="f" cx="22.5" cy="25.5" r="2.6"/><circle class="f" cx="20" cy="29.5" r="2.6"/>',
bauble: '<path d="M20 1v8"/><rect x="16.5" y="9" width="7" height="4" rx="1"/><circle cx="20" cy="25" r="12"/><path d="M8.6 22c7 3.5 15.8 3.5 22.8 0M9 28.5c7 3.5 15 3.5 22 0"/><path class="f" d="M20 17.5l1 2.5 2.5 1-2.5 1-1 2.5-1-2.5-2.5-1 2.5-1z"/>',
tree: '<path d="M20 6 10 18h5L8 28h6L5 37h30l-9-9h6l-7-10h5z"/><path d="M20 37v3"/><path class="f" d="M20 0l1.2 2.8 3 .3-2.3 2 .7 3-2.6-1.6-2.6 1.6.7-3-2.3-2 3-.3z"/><circle class="f" cx="16" cy="24" r="1.3"/><circle class="f" cx="24" cy="31" r="1.3"/><circle class="f" cx="22" cy="16" r="1.1"/>',
bow: '<path d="M20 17c-5-7-15-8-15-2s10 5 15 2zm0 0c5-7 15-8 15-2s-10 5-15 2z"/><circle cx="20" cy="17" r="2.4"/><path d="M18.5 19 13 34l4-1.2 2.5 3.4 1-16.7M21.5 19 27 34l-4-1.2-2.5 3.4-1-16.7"/>',
bell: '<path d="M20 4v4"/><path d="M11 29c2.2-2.4 2.2-6.5 2.2-10.5a6.8 6.8 0 0 1 13.6 0c0 4 0 8.1 2.2 10.5z"/><path d="M9 29h22"/><circle class="f" cx="20" cy="32.5" r="2.4"/><path d="M15.5 15c1-2 2.3-3 3.8-3.2"/>',
sprig: '<path d="M6 35C14 27 22 17 33 5"/><path d="M11 29.5c-4 .3-6.4-1.6-7.4-4.6 3.8-.4 6.3 1.5 7.4 4.6zM15.5 24.4c-3.7-1-5.3-3.7-5.3-6.9 3.6.9 5.2 3.6 5.3 6.9zM20 19c-3.5-1.2-4.8-4-4.6-7.2 3.4 1.2 4.8 4 4.6 7.2zM16.6 29c.9-3.8 3.5-5.5 6.7-5.6-.8 3.7-3.4 5.4-6.7 5.6zM21.3 23.6c.9-3.8 3.4-5.6 6.6-5.8-.7 3.7-3.3 5.5-6.6 5.8zM25.8 18c.8-3.6 3.2-5.3 6.3-5.5-.7 3.5-3.1 5.3-6.3 5.5z"/>',
flake: (function () { var h = ''; for (var a = 0; a < 360; a += 60) h += '<path transform="rotate(' + a + ' 20 20)" d="M20 20V3M20 8.5l-4-4M20 8.5l4-4M20 14l-3-2.5M20 14l3-2.5"/>'; return h + '<circle cx="20" cy="20" r="2.2"/>'; })(),
balls: '<path d="M12 0v15M27 0v21M34 0v9"/><circle cx="12" cy="19.5" r="4.5"/><circle cx="27" cy="27" r="6"/><path d="M23 25.5c2.5 1.5 5.5 1.5 8 0"/><path class="f" d="M34 11l1 2.4 2.4 1-2.4 1-1 2.4-1-2.4-2.4-1 2.4-1z"/>'
};
var ORN_ORDER = ['stars', 'holly', 'bauble', 'tree', 'bow', 'bell', 'sprig', 'flake', 'balls'];
function orn(name, cls) { return '<span class="adv-orn' + (cls ? ' ' + cls : '') + '" aria-hidden="true"><svg viewBox="0 0 40 40">' + ORN[name] + '</svg></span>'; }
var CORNER = '<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M60 14h52M14 60v52"/><path d="M68 21h26M21 68v26" opacity=".55"/><path d="M90 9l5 5-5 5-5-5zM9 90l5 5-5 5-5-5z" fill="currentColor" stroke="none"/>' +
'<circle cx="40" cy="40" r="27" stroke-dasharray="1 4"/><circle class="med" cx="40" cy="40" r="18"/><g class="pet"><ellipse cx="40" cy="40" rx="2.8" ry="12"/><ellipse cx="40" cy="40" rx="2.8" ry="12" transform="rotate(45 40 40)"/><ellipse cx="40" cy="40" rx="2.8" ry="12" transform="rotate(90 40 40)"/><ellipse cx="40" cy="40" rx="2.8" ry="12" transform="rotate(135 40 40)"/></g>' +
'<circle class="dot ctr" cx="40" cy="40" r="2.6"/><circle class="dot" cx="104" cy="14" r="2.4"/><circle class="dot" cx="112" cy="14" r="2.4"/><circle class="dot" cx="14" cy="104" r="2.4"/><circle class="dot" cx="14" cy="112" r="2.4"/></svg>';
var MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];
var preview = '';
try {
var q = (location.search.match(/[?&]ny=([^&#]+)/) || [])[1];
if (q === 'off') sessionStorage.removeItem('iris-ny');
else if (q && /^\d{4}-\d{2}-\d{2}$/.test(q)) sessionStorage.setItem('iris-ny', q);
preview = sessionStorage.getItem('iris-ny') || '';
} catch (_) { }
function iso(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
function today() { return window.IRIS_ADV_DATE || preview || iso(new Date()); }
var enabled = A.on || !!preview || !!window.IRIS_ADV_DATE;
function nyOn() { var t = today(); return enabled && t >= A.nyFrom && t <= A.nyTo; }
function advOn() { var t = today(); return enabled && t >= A.start && t <= A.nyTo; }
function dayISO(n) { return A.start.slice(0, 8) + ('0' + n).slice(-2); }
function openDay() { // сколько окошек уже можно открыть
var t = today();
if (t < A.start) return 0;
if (t.slice(0, 7) !== A.start.slice(0, 7)) return A.days.length;
return Math.min(A.days.length, Number(t.slice(8)));
}
function daysToNY() { var t = today(), y = Number(t.slice(0, 4)), d = new Date(t + 'T12:00:00'), ny = new Date((y + 1) + '-01-01T12:00:00'); return Math.round((ny - d) / 864e5); }
function plural(n, a, b, c) { var m = n % 10, h = n % 100; return m === 1 && h !== 11 ? a : m >= 2 && m <= 4 && (h < 10 || h >= 20) ? b : c; }
function st() { return C ? C.state() : {}; }
function isTeacher() { var s = st(); return s.role === 'teacher' || document.body.classList.contains('teacher-access'); }
function isStudent() { var s = st(); return !!C && !isTeacher() && s.profile && s.profile !== 'teacher'; }
function me() { return st().profile || 'guest'; }
function autoTier() {
var data = [];
try { data = JSON.parse(($('#platform-data') || {}).textContent || '[]'); } catch (_) { }
var lv = data.filter(function (d) { return d.owner === me() && d.level; }).map(function (d) { return d.level; });
var l = lv.length ? lv[lv.length - 1] : '';
return /B1|B2|C1|Intermediate|Upper/i.test(l) && !/^A/.test(l) ? 'b' : 'a';
}
function store() {
var key = 'iris-adv:' + me(), s = null;
if (isStudent()) { var f = C.profile().fields['iris-advent']; s = f && f.adv; }
if (!s) { try { s = JSON.parse(localStorage.getItem(key) || 'null'); } catch (_) { } }
s = s && typeof s === 'object' ? s : {};
s.o = s.o || {}; s.r = s.r || {};
return s;
}
function save(s) {
try { localStorage.setItem('iris-adv:' + me(), JSON.stringify(s)); } catch (_) { }
if (!isStudent()) return;
var n = Object.keys(s.o).length, stars = Object.keys(s.r).filter(function (k) { return s.r[k] === 1; }).length;
C.profile().fields['iris-advent'] = { value: '🎄 Адвент: открыто ' + n + ' из ' + A.days.length + ', ⭐ ' + stars, status: '', attempted: false, revealed: false, earned: false, adv: s };
try { C.save(); } catch (_) { }
}
function tier() { var s = store(); return s.tier || autoTier(); }
function speak(t) {
if (window.irisSpeak) { window.irisSpeak(t); return; }
try { var u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (_) { }
}
function bootIcon(i) { var e = document.querySelectorAll('#iris-boot .ib-row>svg:not(.ib-spark)')[i]; return e ? e.outerHTML.replace(/ style="[^"]*"/, '') : ''; }
function bootBow() { var e = $('#iris-boot .ib-bow'); return e ? e.outerHTML.replace(/ class="[^"]*"/, '') : ''; }
var HANG = [['54%', 22, 2], ['61%', 10, 4], ['68%', 28, 3], ['75%', 14, 5]]; // [где, длина ниточки, рисунок]
var snow = null;
function snowOn() { try { return localStorage.getItem('iris-snow') !== 'off'; } catch (_) { return true; } }
function startSnow() {
if (snow || !snowOn() || (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
var cv = document.createElement('canvas');
cv.id = 'iris-snow'; cv.setAttribute('aria-hidden', 'true');
document.body.appendChild(cv);
var ctx = cv.getContext('2d'), W = 0, H = 0, dpr = Math.min(2, window.devicePixelRatio || 1), flakes = [], raf = 0;
function size() { W = innerWidth; H = innerHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
size();
var COL = ['#c9a35e', '#dfab46', '#c9a35e', '#a3172b', 'dot'];
var N = Math.round(Math.min(46, Math.max(20, W * H / 26000)));
for (var i = 0; i < N; i++) flakes.push({ x: Math.random() * W, y: Math.random() * H, r: 3 + Math.random() * 4.5, s: .2 + Math.random() * .45, w: Math.random() * 6.28, d: .3 + Math.random() * .6, a: Math.random() * 6.28, va: (Math.random() - .5) * .03, t: Math.random() * 6.28, c: COL[i % COL.length] });
function star(f) {
ctx.save(); ctx.translate(f.x, f.y); ctx.rotate(f.a); ctx.scale(f.r / 5, f.r / 5);
ctx.beginPath(); ctx.moveTo(0, -5); ctx.lineTo(1.1, -1.1); ctx.lineTo(5, 0); ctx.lineTo(1.1, 1.1); ctx.lineTo(0, 5); ctx.lineTo(-1.1, 1.1); ctx.lineTo(-5, 0); ctx.lineTo(-1.1, -1.1); ctx.closePath();
ctx.fillStyle = f.c; ctx.fill(); ctx.restore();
}
function frame() {
ctx.clearRect(0, 0, W, H);
for (var i = 0; i < flakes.length; i++) {
var f = flakes[i];
f.y += f.s; f.w += .01; f.x += Math.sin(f.w) * f.d * .3; f.a += f.va; f.t += .035;
if (f.y > H + 8) { f.y = -8; f.x = Math.random() * W; }
ctx.globalAlpha = .35 + .65 * (.5 + .5 * Math.sin(f.t));
if (f.c === 'dot') {
ctx.beginPath(); ctx.arc(f.x, f.y, f.r * .42, 0, 6.283);
ctx.fillStyle = '#fffaf1'; ctx.fill(); ctx.lineWidth = 1; ctx.strokeStyle = '#dcc39a'; ctx.stroke();
} else star(f);
}
ctx.globalAlpha = 1;
raf = requestAnimationFrame(frame);
}
frame();
window.addEventListener('resize', size);
document.addEventListener('visibilitychange', function () { if (document.hidden) cancelAnimationFrame(raf); else if (snow) { cancelAnimationFrame(raf); frame(); } });
snow = { stop: function () { cancelAnimationFrame(raf); cv.remove(); snow = null; } };
}
function decorate() {
if (!nyOn()) { document.body.classList.remove('iris-ny'); if (snow) snow.stop(); return; }
document.body.classList.add('iris-ny');
if (!$('#iris-garland')) {
var g = document.createElement('div');
g.id = 'iris-garland'; g.setAttribute('aria-hidden', 'true');
var h = '<div class="ny-rib"></div><div class="ny-bow">' + bootBow() + '</div>';
HANG.forEach(function (x, j) { h += '<span class="ny-hang" style="--l:' + x[0] + ';--len:' + x[1] + 'px;--t:' + (3.2 + j * .35) + 's;--d:-' + (j * .7) + 's">' + bootIcon(x[2]) + '</span>'; });
g.innerHTML = h;
document.body.appendChild(g);
}
startSnow();
}
function banner() {
var home = $('#screen-home'), old = $('#iris-adv-banner');
if (!advOn() || !home) { if (old) old.remove(); return; }
var intro = $('.home-intro', home);
if (!intro) return;
var box = old || document.createElement('section');
box.id = 'iris-adv-banner'; box.className = 'adv-banner';
if (intro.nextElementSibling !== box) intro.insertAdjacentElement('afterend', box);
var n = openDay(), s = store(), opened = Object.keys(s.o).length, left = daysToNY(), todayOpen = n && !s.o[n];
var parade = '';
for (var i = 0; i < 7; i++) parade += bootIcon(i).replace('<svg', '<svg style="--i:' + i + '"');
var html = '<div class="adv-b-snow" aria-hidden="true"></div>' + (parade ? '<div class="adv-b-parade" aria-hidden="true">' + parade + '</div>' : '') + '<div class="adv-b-txt"><div class="adv-b-kick">Адвент-календарь Iris School</div><b>' +
(n <= A.days.length && todayOpen ? 'Окошко №' + n + ' ждёт тебя!' : opened >= A.days.length ? 'Все окошки открыты! ⭐' : 'Сегодняшнее окошко открыто ✨') + '</b><small>' +
(left > 0 && left <= 31 ? 'До Нового года ' + left + ' ' + plural(left, 'день', 'дня', 'дней') + ' · ' : '') + 'открыто ' + opened + ' из ' + A.days.length + '</small></div>' +
'<div class="adv-b-acts"><button type="button" class="adv-b-btn' + (todayOpen ? ' pulse' : '') + '" data-adv-open>Открыть</button>' +
'<button type="button" class="adv-b-snowbtn" data-adv-snow aria-label="Искорки: включить или выключить" title="Искорки">' + (snowOn() ? '✨' : '🌙') + '</button></div>';
if (box.innerHTML !== html) box.innerHTML = html;
}
function fab() {
var b = $('#iris-adv-fab'), home = $('#screen-home'), show = advOn() && !(home && !home.hidden && $('#iris-adv-banner'));
if (!show) { if (b) b.remove(); return; }
if (!b) { b = document.createElement('button'); b.id = 'iris-adv-fab'; b.type = 'button'; b.setAttribute('data-adv-open', ''); b.setAttribute('aria-label', 'Адвент-календарь'); b.innerHTML = bootIcon(3) || '🎄'; document.body.appendChild(b); }
var s = store(), n = openDay();
b.classList.toggle('has-due', !!(n && !s.o[n]));
}
var ORDER = [12, 3, 25, 7, 18, 1, 22, 9, 15, 28, 5, 20, 31, 11, 2, 26, 14, 8, 24, 17, 4, 29, 10, 21, 6, 13, 27, 19, 16, 23, 30];
var SIZE = { 25: 'big', 31: 'big', 3: 'w', 8: 'w', 14: 'w', 20: 'w', 27: 'w', 12: 'w', 6: 't', 11: 't', 17: 't', 22: 't', 29: 't' }; // 31 + 6 + 6 + 5 = 48 клеток: ровно 12 рядов по 4 или 8 по 6
var DES = ['red', 'white', 'gold', 'dots', 'pine', 'lines', 'red', 'vstripe', 'white', 'lattice', 'gold', 'candy'];
var RING = { dots: 1, lines: 1, vstripe: 1, lattice: 1, candy: 1 };
function lid(d, i, label) {
var size = SIZE[d] || '', des = DES[i % DES.length];
if (size === 'big') des = d === 31 ? 'pine' : 'red';
var corner = (d % 2) ? ['tl', 'o-bl'] : ['br', 'o-tr'];
if (RING[des]) return { cls: 'd-' + des, html: '<b class="adv-num c ring">' + d + '</b>' + label };
return { cls: 'd-' + des, html: orn(size === 'big' ? (d === 31 ? 'stars' : 'tree') : ORN_ORDER[d % ORN_ORDER.length], corner[1]) + '<b class="adv-num ' + corner[0] + '">' + d + '</b>' + label };
}
function render() {
var ov = $('#iris-adv');
if (!ov) {
ov = document.createElement('div');
ov.id = 'iris-adv'; ov.className = 'adv'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); ov.setAttribute('aria-label', 'Адвент-календарь');
document.body.appendChild(ov);
}
var s = store(), n = openDay(), t = tier(), stars = Object.keys(s.r).filter(function (k) { return s.r[k] === 1; }).length, opened = Object.keys(s.o).length;
var doors = ORDER.map(function (d, i) {
var day = A.days[d - 1], can = d <= n, isOpen = !!s.o[d], L = lid(d, i, d === n && !isOpen ? '<small>сегодня</small>' : '');
return '<button type="button" class="adv-door ' + L.cls + (SIZE[d] ? ' ' + SIZE[d] : '') + (isOpen ? ' open' : '') + (can ? '' : ' locked') + (d === n && !isOpen ? ' today' : '') + '" data-d="' + d + '" aria-label="Окошко ' + d + (can ? '' : ', откроется ' + d + ' декабря') + '">' +
'<span class="adv-in"><span class="adv-emo">' + day.e + '</span>' + (s.r[d] === 1 ? '<span class="adv-star">⭐</span>' : '') + '</span>' +
'<span class="adv-lid">' + L.html + '</span></button>';
}).join('');
ov.innerHTML = '<div class="adv-sky" aria-hidden="true"></div><div class="adv-wrap"><button type="button" class="adv-x" data-adv-close aria-label="Закрыть">✕</button>' +
'<div class="adv-head"><span class="adv-corner l">' + CORNER + '</span><span class="adv-corner r">' + CORNER + '</span><div class="adv-kick">IRIS SCHOOL</div><h2><small>Happy</small>Holidays</h2>' +
'<p>Адвент-календарь: каждый день открывается новое окошко — факт, шутка или слово дня и маленькое задание. ⭐ за верный ответ!</p></div>' +
'<div class="adv-stats"><span>🎁 <b>' + opened + '</b> из ' + A.days.length + '</span><span>⭐ <b>' + stars + '</b></span>' +
'<span class="adv-tier" role="group" aria-label="Уровень заданий"><button type="button" data-adv-tier="a" class="' + (t === 'a' ? 'on' : '') + '">Проще</button><button type="button" data-adv-tier="b" class="' + (t === 'b' ? 'on' : '') + '">Сложнее</button></span>' + (window.irisNyGames ? '<button type="button" class="adv-gbtn" data-nyg-open>🎄 Новогодние игры</button>' : '') + '</div>' +
'<div class="adv-grid">' + doors + '</div><p class="adv-foot">Адвент-календарь Iris School<br>' + A.days.length + ' окошко до Нового года<span>Пропустили день? Ничего страшного — прошлые окошки можно открыть в любой момент.</span></p></div><div class="adv-toast" aria-live="polite"></div>';
ov.hidden = false;
document.documentElement.classList.add('adv-lock');
}
function open() { render(); }
function close() {
var ov = $('#iris-adv');
if (ov) ov.hidden = true;
document.documentElement.classList.remove('adv-lock');
banner(); fab();
}
function toast(msg) {
var t = $('#iris-adv .adv-toast');
if (!t) return;
t.textContent = msg; t.classList.remove('show'); void t.offsetWidth; t.classList.add('show');
}
function burst(el, n, chars, big) {
var r = el.getBoundingClientRect(), box = document.createElement('div');
box.className = 'adv-burst' + (big ? ' big' : ''); box.style.left = (r.left + r.width / 2) + 'px'; box.style.top = (r.top + r.height / 2) + 'px';
var h = '';
for (var i = 0; i < n; i++) {
var a = Math.random() * 6.283, dist = 50 + Math.random() * 90;
h += '<i style="--x:' + Math.round(Math.cos(a) * dist) + 'px;--y:' + Math.round(Math.sin(a) * dist) + 'px;--d:' + (Math.random() * .15).toFixed(2) + 's">' + chars[i % chars.length] + '</i>';
}
box.innerHTML = h;
document.body.appendChild(box);
setTimeout(function () { box.remove(); }, 1300);
}
function card(d) {
var day = A.days[d - 1], t = tier(), L = day[t], s = store(), done = s.r[d];
var c = document.createElement('div');
c.className = 'adv-card-wrap' + (day.k === 'wish' ? ' fireworks' : '');
var opts = L.o.map(function (o, i) {
var cls = done ? (i === L.ok ? ' ok' : '') : '';
return '<button type="button" class="adv-opt' + cls + '" data-i="' + i + '"' + (done ? ' disabled' : '') + '>' + esc(o) + '</button>';
}).join('');
var dt = dayISO(d).split('-');
c.innerHTML = '<div class="adv-card" role="document"><button type="button" class="adv-x" data-adv-card-close aria-label="Закрыть">✕</button>' +
'<div class="adv-c-top"><div class="adv-stamp"><span><span class="adv-c-emo">' + day.e + '</span><i>' + dt[0] + '</i></span><div class="adv-mark">Iris<br>School<br>' + Number(dt[2]) + '.' + dt[1] + '</div></div>' +
'<div><div class="adv-c-kick">' + esc(A.kinds[day.k] || '') + ' · ' + Number(dt[2]) + ' ' + MONTHS[Number(dt[1]) - 1] + '</div><h3>' + esc(day.t) + '</h3></div></div><div class="adv-c-line"></div>' +
'<p class="adv-c-en">' + esc(L.en) + ' <button type="button" class="adv-say" data-say-adv="' + esc(L.say || L.en) + '" aria-label="Послушать">🔊</button></p>' +
(t === 'a' ? '<p class="adv-c-ru">' + esc(L.ru) + '</p>' : '<button type="button" class="adv-ru-btn" data-adv-ru>Показать перевод</button><p class="adv-c-ru" hidden>' + esc(L.ru) + '</p>') +
'<div class="adv-q"><b>' + esc(L.q) + '</b><div class="adv-opts" data-d="' + d + '">' + opts + '</div><div class="adv-fb" aria-live="polite">' +
(done === 1 ? '✅ Верно! ⭐' : done === 2 ? '✅ Правильный ответ отмечен зелёным.' : '') + '</div></div>' +
'<button type="button" class="adv-done" data-adv-card-close>' + (d < A.days.length ? 'Закрыть · завтра новое окошко ✨' : 'С Новым годом! 🥂') + '</button></div>';
$('#iris-adv').appendChild(c);
requestAnimationFrame(function () { c.classList.add('in'); });
if (day.k === 'wish') setTimeout(function () { burst(c.querySelector('.adv-stamp'), 26, ['🎆', '✨', '🎇', '⭐', '🎉'], true); }, 350);
}
function openDoor(btn) {
var d = Number(btn.getAttribute('data-d')), s = store();
if (btn.classList.contains('locked')) {
btn.classList.remove('shake'); void btn.offsetWidth; btn.classList.add('shake');
toast('Это окошко откроется ' + d + ' декабря ❄️');
return;
}
if (!s.o[d]) {
s.o[d] = Date.now(); save(s);
btn.classList.add('opening', 'open'); btn.classList.remove('today');
burst(btn, 16, ['✨', '❄️', '⭐', '✦']);
setTimeout(function () { card(d); }, 650);
} else card(d);
}
function answer(b) {
var box = b.parentNode, d = Number(box.getAttribute('data-d')), day = A.days[d - 1], L = day[tier()], s = store();
if (s.r[d]) return;
var i = Number(b.getAttribute('data-i')), ok = i === L.ok;
s.r[d] = ok ? 1 : 2; save(s);
Array.prototype.forEach.call(box.children, function (x, j) { x.disabled = true; if (j === L.ok) x.classList.add('ok'); else if (x === b) x.classList.add('bad'); });
var fb = box.parentNode.querySelector('.adv-fb');
fb.innerHTML = ok ? '✅ Верно! +⭐' : '❌ Почти! Правильный ответ — зелёный. Завтра получится!';
if (ok) burst(b, 12, ['⭐', '✨', '🌟']);
var door = $('#iris-adv .adv-door[data-d="' + d + '"] .adv-in');
if (ok && door && !door.querySelector('.adv-star')) door.insertAdjacentHTML('beforeend', '<span class="adv-star">⭐</span>');
var stt = $('#iris-adv .adv-stats');
if (stt) stt.children[1].innerHTML = '⭐ <b>' + Object.keys(s.r).filter(function (k) { return s.r[k] === 1; }).length + '</b>';
}
document.addEventListener('click', function (e) {
var t = e.target;
if (!t || !t.closest) return;
if (t.closest('[data-adv-open]')) { open(); return; }
if (t.closest('[data-adv-snow]')) {
var on = snowOn();
try { localStorage.setItem('iris-snow', on ? 'off' : 'on'); } catch (_) { }
if (on && snow) snow.stop(); else startSnow();
banner(); return;
}
if (!t.closest('#iris-adv')) return;
var x;
if (t.closest('[data-adv-card-close]')) { var w = t.closest('.adv-card-wrap'); if (w) { w.classList.remove('in'); setTimeout(function () { w.remove(); }, 250); } return; }
if (t.classList.contains('adv-card-wrap')) { t.classList.remove('in'); setTimeout(function () { t.remove(); }, 250); return; }
if (t.closest('[data-adv-close]')) { close(); return; }
if ((x = t.closest('[data-adv-tier]'))) { var s = store(); s.tier = x.getAttribute('data-adv-tier'); save(s); render(); return; }
if ((x = t.closest('.adv-door'))) { openDoor(x); return; }
if ((x = t.closest('.adv-opt'))) { answer(x); return; }
if ((x = t.closest('[data-say-adv]'))) { speak(x.getAttribute('data-say-adv')); return; }
if ((x = t.closest('[data-adv-ru]'))) { x.nextElementSibling.hidden = false; x.remove(); }
});
document.addEventListener('keydown', function (e) {
if (e.key !== 'Escape') return;
var w = $('#iris-adv .adv-card-wrap');
if (w) w.remove(); else if ($('#iris-adv') && !$('#iris-adv').hidden) close();
});
function tick() { try { decorate(); banner(); fab(); } catch (_) { } }
function boot() {
tick();
var h = $('#screen-home');
if (h) new MutationObserver(function () { if (advOn() && $('.home-intro', h) && !$('#iris-adv-banner', h)) banner(); }).observe(h, { childList: true });
window.addEventListener('hashchange', function () { setTimeout(fab, 80); });
document.addEventListener('click', function () { setTimeout(fab, 120); }, true);
setInterval(tick, 60000); // в полночь откроется новое окошко без перезагрузки
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
window.irisAdvent = { open: open, close: close, on: advOn, ny: nyOn, today: today, refresh: function () { enabled = A.on || !!preview || !!window.IRIS_ADV_DATE; tick(); var ov = $('#iris-adv'); if (ov && !ov.hidden) render(); } };
})();
(function () {
'use strict';
var R = '#b3262f', R2 = '#8a1c25', G = '#d9a441', CR = '#f6efe2', S = '#87a07a', S2 = '#5f7d5a', P = '#2f5d46', BR = '#a8703f';
function bowAt(x, y, k, col, col2) {
return '<g transform="translate(' + x + ' ' + y + ') scale(' + k + ') translate(-24 -21)"><path d="M24 21C19 13 8 9 6 14c-2 6 9 9 18 7z" fill="' + col + '"/><path d="M24 21c5-8 16-12 18-7 2 6-9 9-18 7z" fill="' + col + '"/>' +
'<path d="M24 21C20 16 12 13 10 15c2 2 8 5 14 6zM24 21c4-5 12-8 14-6-2 2-8 5-14 6z" fill="' + col2 + '" opacity=".5"/><path d="M22.5 22 15 40l4.5-1.5L21 43l4-21zM25.5 22 33 40l-4.5-1.5L27 43l-4-21z" fill="' + col + '"/>' +
'<ellipse cx="24" cy="21.5" rx="3.2" ry="3" fill="' + col2 + '"/></g>';
}
var shine = function (d) { return '<path d="' + d + '" stroke="#fff" stroke-opacity=".6" stroke-width="2.2" stroke-linecap="round" fill="none"/>'; };
var cap = '<path d="M24 1v9" stroke="#a8874f" stroke-width="1.1"/><rect x="20.5" y="9" width="7" height="5" rx="1.3" fill="' + G + '"/><path d="M21 11.5h6" stroke="#b78a33" stroke-width=".8"/>';
var leaf = function (x, y, a, l, c) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + (l || 5) + '" ry="' + ((l || 5) * 0.42) + '" transform="rotate(' + a + ' ' + x + ' ' + y + ')" fill="' + (c || S) + '"/>'; };
var ST = {
bow: bowAt(24, 21, 1, R, R2),
bowgreen: bowAt(24, 21, 1, '#2f6a4f', '#1f4a37'),
ball: cap + '<circle cx="24" cy="29" r="14" fill="' + R + '"/><path d="M10.6 26c8 4.5 19 4.5 26.8 0" stroke="' + G + '" stroke-width="2.4" fill="none"/><path d="M11 32c8 4 18 4 26 0" stroke="' + G + '" stroke-width="1" stroke-dasharray="1 2.5" fill="none"/>' +
'<circle cx="24" cy="29" r="14" fill="none" stroke="' + R2 + '" stroke-opacity=".35" stroke-width="2"/>' + shine('M15 23a11 11 0 0 1 7-6'),
stripe: '<path d="M24 0v10" stroke="#a8874f" stroke-width="1.1"/>' + bowAt(24, 9, 0.32, '#2f6a4f', '#1f4a37') + '<rect x="21" y="11" width="6" height="4" rx="1.2" fill="#c9a35e"/><circle cx="24" cy="30" r="14" fill="' + P + '"/>' +
'<ellipse cx="24" cy="30" rx="4.6" ry="14" fill="none" stroke="' + CR + '" stroke-width="1.8"/><ellipse cx="24" cy="30" rx="9.8" ry="13.6" fill="none" stroke="' + CR + '" stroke-width="1.8"/>' + shine('M15 24a11 11 0 0 1 6-7'),
ornate: cap + '<circle cx="24" cy="29" r="14" fill="#6d9270"/><g stroke="#e8efe0" stroke-width="1.3" fill="none" stroke-linecap="round"><path d="M13 30c3-6 8-6 10-1s7 6 11 0"/><path d="M14 24c4 3 8-1 6-5M30 19c-2 4 2 7 6 5M15 36c3-3 7-1 6 3M27 40c0-4 5-5 7-2"/><path d="M24 15v4M24 39v4"/></g>' +
'<circle cx="24" cy="29" r="14" fill="none" stroke="#3f6447" stroke-opacity=".5" stroke-width="2"/>',
star: '<path d="M24 4l5.4 11.8 12.8 1.3-9.6 8.6 2.8 12.6L24 31.9l-11.4 6.4 2.8-12.6-9.6-8.6 12.8-1.3z" fill="' + G + '"/><path d="M24 9.5l3.7 8 8.6.9-6.5 5.8" fill="none" stroke="#f3d48a" stroke-width="1.6" stroke-linecap="round"/>',
cane: '<path d="M29 45V16a7.5 7.5 0 0 0-15 0v3" stroke="' + CR + '" stroke-width="6.5" fill="none" stroke-linecap="round"/><path d="M29 45V16a7.5 7.5 0 0 0-15 0v3" stroke="' + R + '" stroke-width="6.5" fill="none" stroke-dasharray="3 4"/>' + bowAt(29, 21, 0.33, '#2f6a4f', '#1f4a37'),
wreath: '<circle cx="24" cy="24" r="13" fill="none" stroke="#6f9070" stroke-width="8.5"/><circle cx="24" cy="24" r="13" fill="none" stroke="#4d7150" stroke-width="3.4" stroke-dasharray="1.6 4.2"/><circle cx="24" cy="24" r="16" fill="none" stroke="#9bb48b" stroke-width="1.4" stroke-dasharray="2 5"/>' +
[20, 75, 130, 200, 250, 310].map(function (a) { var r = a * Math.PI / 180; return '<circle cx="' + (24 + 13 * Math.cos(r)).toFixed(1) + '" cy="' + (24 + 13 * Math.sin(r)).toFixed(1) + '" r="2" fill="' + R + '"/>'; }).join('') + bowAt(24, 37, 0.42, R, R2),
sweater: '<path d="M17 9c2 3 12 3 14 0l9 5 5 16-6 2-3-9v21H12V23l-3 9-6-2 5-16z" fill="' + S + '"/><path d="M17 9c2 3 12 3 14 0" stroke="#6c8762" stroke-width="2.4" fill="none"/><rect x="12" y="25" width="24" height="7" fill="' + R + '"/>' +
'<path d="M12 28.5l3-2 3 2 3-2 3 2 3-2 3 2 3-2 3 2" stroke="' + CR + '" stroke-width="1.1" fill="none"/><path d="M12 40h24M5 28l6 2M43 28l-6 2" stroke="#6c8762" stroke-width="1.6"/><path d="M18 18l1.5 1.5M24 17l1.5 1.5M30 18l1.5 1.5" stroke="' + CR + '" stroke-width="1.2"/>',
hat: '<path d="M9 34c0-15 6-22 15-22s15 7 15 22z" fill="' + S + '"/><path d="M10 27c3-3 6 3 9 0s6 3 9 0 6 3 9 0" stroke="' + R + '" stroke-width="2.2" fill="none"/><path d="M12 21c3-3 6 3 9 0s6 3 9 0 4 2 6 1" stroke="' + CR + '" stroke-width="1.7" fill="none"/>' +
'<rect x="7" y="32" width="34" height="10" rx="4.5" fill="#f1eadc"/><path d="M12 33.5v7M17 33.5v7M22 33.5v7M27 33.5v7M32 33.5v7M37 33.5v7" stroke="#ddd2bd" stroke-width="1"/><circle cx="24" cy="10" r="6" fill="#f1eadc"/><circle cx="22.5" cy="8.5" r="2" fill="#fff"/>',
mistletoe: '<path d="M24 14C22 22 16 30 10 38M24 14c1 9 5 17 11 24M24 14c0 9-1 18-2 27" stroke="#6c8762" stroke-width="1.4" fill="none"/>' +
leaf(16, 27, -40, 6) + leaf(12, 34, -20, 5.5, '#9bb48b') + leaf(20, 33, 70, 5) + leaf(31, 27, 40, 6, '#9bb48b') + leaf(35, 35, 20, 5.5) + leaf(27, 33, -70, 5) + leaf(22, 41, 80, 5, '#9bb48b') +
'<circle cx="23" cy="22" r="2" fill="' + R + '"/><circle cx="26" cy="23.5" r="2" fill="' + R + '"/><circle cx="24" cy="26" r="2" fill="' + R2 + '"/>' + bowAt(24, 13, 0.55, R, R2),
cocoa: '<path d="M18 8c-2 3 2 4 0 7M24 7c-2 3 2 4 0 7M30 8c-2 3 2 4 0 7" stroke="#c9b9a2" stroke-width="1.3" fill="none" stroke-linecap="round"/><path d="M33 23h3.5a5.5 5.5 0 0 1 0 11H33" stroke="' + R + '" stroke-width="3.2" fill="none"/>' +
'<path d="M10 19h24v17a7 7 0 0 1-7 7H17a7 7 0 0 1-7-7z" fill="' + R + '"/><ellipse cx="22" cy="19" rx="12" ry="3.2" fill="#f1eadc"/><rect x="15" y="15" width="5" height="5" rx="1.5" fill="#fff" transform="rotate(-12 17 17)"/><rect x="23" y="14.5" width="5" height="5" rx="1.5" fill="#fff" transform="rotate(10 25 17)"/>' +
'<path d="M22 27v8M18.5 29l7 4M25.5 29l-7 4" stroke="' + CR + '" stroke-width="1.3" stroke-linecap="round"/>',
bell: '<path d="M24 10c-7 0-10 6-10 13 0 6-2 9-5 12h30c-3-3-5-6-5-12 0-7-3-13-10-13z" fill="' + G + '"/><path d="M17 23c0-5 2-8 5-9" stroke="#f3d48a" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M9 35h30" stroke="#b78a33" stroke-width="2"/><circle cx="24" cy="38.5" r="3" fill="#a8874f"/>' + bowAt(24, 10, 0.5, R, R2),
gift: '<rect x="8" y="21" width="32" height="22" rx="2" fill="' + R + '"/><rect x="6" y="15" width="36" height="8" rx="2" fill="#c43a40"/><rect x="21" y="15" width="6" height="28" fill="' + CR + '"/><path d="M8 25h32" stroke="' + R2 + '" stroke-opacity=".4" stroke-width="2"/>' + bowAt(24, 14, 0.5, CR, '#ddd2bd'),
giftgreen: '<rect x="8" y="21" width="32" height="22" rx="2" fill="' + P + '"/><path d="M12 21v22M18 21v22M30 21v22M36 21v22" stroke="#4d7c62" stroke-width="2.2"/><rect x="6" y="15" width="36" height="8" rx="2" fill="#3b6f55"/><rect x="21" y="15" width="6" height="28" fill="' + R + '"/>' + bowAt(24, 14, 0.5, R, R2),
giftcream: '<rect x="8" y="21" width="32" height="22" rx="2" fill="#f1e6d2"/><g fill="' + R + '" opacity=".75"><circle cx="13" cy="27" r="1.3"/><circle cx="19" cy="34" r="1.3"/><circle cx="32" cy="29" r="1.3"/><circle cx="35" cy="38" r="1.3"/><circle cx="14" cy="39" r="1.3"/></g><rect x="6" y="15" width="36" height="8" rx="2" fill="#e8dbc3"/><rect x="21" y="15" width="6" height="28" fill="#5f7d5a"/>' + bowAt(24, 14, 0.5, '#5f7d5a', '#40593e'),
stocking: '<path d="M17 11h15v18l6 6a5.5 5.5 0 0 1-7.5 8L18.5 32A6 6 0 0 1 17 28z" fill="' + R + '"/><path d="M31 37l-3.5-3.2M33 34.5l3.5 3" stroke="' + CR + '" stroke-width="5" stroke-linecap="round" opacity=".9"/><rect x="15" y="6" width="19" height="8" rx="2.5" fill="#f1eadc"/>' +
'<path d="M24.5 19l1.2 2.6 2.8.3-2.1 1.9.6 2.8-2.5-1.4-2.5 1.4.6-2.8-2.1-1.9 2.8-.3z" fill="' + G + '"/>',
snowman: '<circle cx="24" cy="34" r="11" fill="#fbfbf8" stroke="#d5dde4" stroke-width="1.2"/><circle cx="24" cy="18.5" r="8" fill="#fbfbf8" stroke="#d5dde4" stroke-width="1.2"/><rect x="15" y="9.5" width="18" height="3" rx="1" fill="#2f3b3a"/><rect x="18" y="2.5" width="12" height="8" rx="1" fill="#2f3b3a"/><rect x="18" y="7.5" width="12" height="2" fill="' + R + '"/>' +
'<circle cx="21" cy="17" r="1.1" fill="#2f3b3a"/><circle cx="27" cy="17" r="1.1" fill="#2f3b3a"/><path d="M24 19.5l6 1.6-6 1.2z" fill="#e07a3f"/><path d="M15.5 25.5c5 2.5 12 2.5 17 0v3.2c-5 2.4-12 2.4-17 0z" fill="' + R + '"/><path d="M28 27.5l2 9 3.5-1-2.5-8.5z" fill="' + R2 + '"/>' +
'<circle cx="24" cy="33" r="1.2" fill="#2f3b3a"/><circle cx="24" cy="38" r="1.2" fill="#2f3b3a"/>',
gingerbread: '<path d="M24 5a7 7 0 0 1 7 7 7 7 0 0 1-1.4 4.2H38a4 4 0 0 1 0 8h-6v6l6 8a4 4 0 0 1-6.6 4.6L24 35l-7.4 7.8A4 4 0 0 1 10 38.2l6-8v-6h-6a4 4 0 0 1 0-8h8.4A7 7 0 0 1 17 12a7 7 0 0 1 7-7z" fill="' + BR + '"/>' +
'<g stroke="#fff" stroke-width="1.2" fill="none" stroke-linecap="round"><path d="M9 18.5c1 1 1 3 0 4M39 18.5c-1 1-1 3 0 4M12.5 38.5c1.5-.5 3 .5 3 2M35.5 38.5c-1.5-.5-3 .5-3 2"/><path d="M21 14.5c1.5 1.5 4.5 1.5 6 0"/></g><circle cx="21.5" cy="11" r="1.1" fill="#fff"/><circle cx="26.5" cy="11" r="1.1" fill="#fff"/><circle cx="24" cy="22" r="1.5" fill="' + R + '"/><circle cx="24" cy="27" r="1.5" fill="#5f7d5a"/>',
flake: '<g stroke="#9fb9cf" stroke-width="2.2" stroke-linecap="round" fill="none">' + [0, 60, 120].map(function (a) { return '<path transform="rotate(' + a + ' 24 24)" d="M24 6v36M24 12l-4-4M24 12l4-4M24 36l-4 4M24 36l4 4"/>'; }).join('') + '</g><circle cx="24" cy="24" r="3" fill="#dbe7f0"/>',
candle: '<path d="M24 4c-4 5-4 9 0 10 4-1 4-5 0-10z" fill="#f2b84b"/><path d="M24 8c-1.6 2.5-1.6 4.5 0 5 1.6-.5 1.6-2.5 0-5z" fill="#fff3c4"/><path d="M24 14v3" stroke="#3b2a20" stroke-width="1"/><rect x="18" y="17" width="12" height="22" rx="2" fill="' + R + '"/><path d="M21 17v8" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>' +
leaf(15, 41, -20, 6) + leaf(33, 41, 20, 6, S2) + '<circle cx="22" cy="40" r="1.8" fill="' + R2 + '"/><circle cx="26" cy="40.5" r="1.8" fill="' + R2 + '"/>',
lights: '<path d="M3 13c13 10 29 10 42 0" stroke="#4d6b52" stroke-width="1.6" fill="none"/>' + [[9, 17.5, R], [17, 21, G], [25, 22, '#6d9ac9'], [33, 20.5, R], [41, 16.5, G]].map(function (b) {
return '<rect x="' + (b[0] - 1.8) + '" y="' + (b[1] - 1) + '" width="3.6" height="3" rx=".8" fill="#a8874f"/><path d="M' + b[0] + ' ' + (b[1] + 2) + 'c-3.5 3.5-3.5 10 0 12 3.5-2 3.5-8.5 0-12z" fill="' + b[2] + '"/>';
}).join(''),
sack: '<path d="M14 18c-8 8-12 21-7 28h34c5-7 1-20-7-28z" fill="' + R + '"/><path d="M14 18c-8 8-12 21-7 28h10c-4-6-5-18 1-28z" fill="' + R2 + '" opacity=".6"/><path d="M15 18h18l-2-6c-4-2-10-2-14 0z" fill="#c43a40"/><rect x="13" y="16.5" width="22" height="4" rx="2" fill="' + G + '"/>' +
'<path d="M28 26c4 2 6 6 5 10" stroke="#fff" stroke-opacity=".5" stroke-width="2" fill="none" stroke-linecap="round"/>' + bowAt(24, 18, 0.4, '#2f6a4f', '#1f4a37'),
magnifier: '<path d="M29 29l12 12" stroke="#7a5235" stroke-width="5" stroke-linecap="round"/><circle cx="20" cy="20" r="13" fill="#dce9f0" fill-opacity=".7" stroke="#c9a35e" stroke-width="3.5"/>' +
'<path d="M20 12l2.3 5 5.4.6-4 3.6 1.2 5.3-4.9-2.8-4.9 2.8 1.2-5.3-4-3.6 5.4-.6z" fill="' + G + '"/>' + shine('M11 16a9 9 0 0 1 5-5'),
elf: '<path d="M10 22l-7-4 5 9zM38 22l7-4-5 9z" fill="#f2c9a5"/><circle cx="24" cy="25" r="13" fill="#f6d5b6"/><path d="M10 20c2-9 8-14 14-14 7 0 12 5 14 14z" fill="#3f7a52"/><path d="M24 6c6-3 13-1 16 4-4-1-7 0-9 2" fill="#3f7a52"/><circle cx="41" cy="11" r="2.6" fill="' + G + '"/>' +
'<rect x="9" y="18" width="30" height="5" rx="2.5" fill="' + R + '"/><circle cx="19" cy="27" r="1.4" fill="#3b2a20"/><circle cx="29" cy="27" r="1.4" fill="#3b2a20"/><circle cx="16" cy="31" r="2.2" fill="#ef9c8f" opacity=".6"/><circle cx="32" cy="31" r="2.2" fill="#ef9c8f" opacity=".6"/><path d="M21 32c2 2 4 2 6 0" stroke="#3b2a20" stroke-width="1.2" fill="none" stroke-linecap="round"/>',
reindeer: '<path d="M16 14c-3-4-3-8-1-11M16 9c-4-1-6-3-7-6M16 11c-1-3 0-5 2-7M32 14c3-4 3-8 1-11M32 9c4-1 6-3 7-6M32 11c1-3 0-5-2-7" stroke="#7a5235" stroke-width="2.6" fill="none" stroke-linecap="round"/>' +
'<path d="M13 17l-6-1 5 6zM35 17l6-1-5 6z" fill="#a77850"/><path d="M24 12c8 0 11 6 11 13 0 6-4 9-5 14-1 4-4 6-6 6s-5-2-6-6c-1-5-5-8-5-14 0-7 3-13 11-13z" fill="#a77850"/><path d="M19 33c0 6 2 10 5 10s5-4 5-10z" fill="#d4ac85"/>' +
'<circle cx="19.5" cy="23" r="1.5" fill="#3b2a20"/><circle cx="28.5" cy="23" r="1.5" fill="#3b2a20"/><circle cx="24" cy="38" r="3.6" fill="#d8303a"/><circle cx="23" cy="37" r="1" fill="#fff" opacity=".7"/>',
penguin: '<ellipse cx="24" cy="28" rx="14" ry="17" fill="#33414d"/><path d="M24 15c6 0 9 6 9 13 0 9-4 15-9 15s-9-6-9-15c0-7 3-13 9-13z" fill="#fbfbf8"/><path d="M10 26c-4 5-4 10-2 12M38 26c4 5 4 10 2 12" stroke="#33414d" stroke-width="4" fill="none" stroke-linecap="round"/>' +
'<circle cx="20.5" cy="20" r="1.5" fill="#33414d"/><circle cx="27.5" cy="20" r="1.5" fill="#33414d"/><path d="M21.5 23.5h5L24 27z" fill="#f0a040"/><path d="M17 44h6M25 44h6" stroke="#f0a040" stroke-width="2.6" stroke-linecap="round"/>',
cat: '<path d="M11 21L9 6l11 8zM37 21l2-15-11 8z" fill="#9c9aa3"/><path d="M12.5 17l-1-7 5 4zM35.5 17l1-7-5 4z" fill="#ecb9b8"/><ellipse cx="24" cy="26" rx="15" ry="13" fill="#a9a7b0"/><path d="M19 15l1 5M24 14v5M29 15l-1 5" stroke="#8b8992" stroke-width="1.6" stroke-linecap="round"/>' +
'<ellipse cx="18.5" cy="25" rx="2" ry="2.6" fill="#7fae5c"/><ellipse cx="29.5" cy="25" rx="2" ry="2.6" fill="#7fae5c"/><path d="M18.5 23.5v3M29.5 23.5v3" stroke="#2f3b2a" stroke-width="1"/><path d="M22.5 29.5h3L24 31z" fill="#e58a96"/>' +
'<path d="M24 31c-1 2-3 2-4 1M24 31c1 2 3 2 4 1M8 29l8 .5M8 33l8-1.5M40 29l-8 .5M40 33l-8-1.5" stroke="#5a5862" stroke-width=".9" fill="none" stroke-linecap="round"/>' + bowAt(24, 40, 0.38, R, R2)
};
var DEFS = '<svg id="iris-ny-defs" width="0" height="0" style="position:absolute;width:0;height:0" aria-hidden="true" focusable="false"><defs>' +
'<filter id="nyf-wc" x="-8%" y="-8%" width="116%" height="116%"><feTurbulence type="fractalNoise" baseFrequency=".08" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="1.7" xChannelSelector="R" yChannelSelector="G"/></filter>' +
'<filter id="nyf-stk" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur in="SourceAlpha" stdDeviation="1.3"/><feComponentTransfer result="d"><feFuncA type="linear" slope="9" intercept="-.3"/></feComponentTransfer><feGaussianBlur in="d" stdDeviation="1.4" result="b"/><feOffset in="b" dy="1.1" result="o"/>' +
'<feFlood flood-color="#5a3423" flood-opacity=".22"/><feComposite in2="o" operator="in" result="sh"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feMerge><feMergeNode in="sh"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' +
'<filter id="nyf-wct" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G"/></filter>' +
'<filter id="nyf-stkt" x="-12%" y="-12%" width="124%" height="124%"><feGaussianBlur in="SourceAlpha" stdDeviation="4.4"/><feComponentTransfer result="d"><feFuncA type="linear" slope="14" intercept="-.1"/></feComponentTransfer><feGaussianBlur in="d" stdDeviation="3" result="b"/><feOffset in="b" dy="2.5" result="o"/>' +
'<feFlood flood-color="#5a3423" flood-opacity=".2"/><feComposite in2="o" operator="in" result="sh"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="w"/><feMerge><feMergeNode in="sh"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' +
'<filter id="nyf-glow" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>' +
'</defs></svg>';
function defs() { if (!document.getElementById('iris-ny-defs') && document.body) document.body.insertAdjacentHTML('afterbegin', DEFS); }
function inner(name) { return ST[name] ? '<g filter="url(#nyf-stk)"><g filter="url(#nyf-wc)">' + ST[name] + '</g></g>' : ''; }
window.irisSticker = function (name, cls) { defs(); return ST[name] ? '<svg class="ny-stk' + (cls ? ' ' + cls : '') + '" viewBox="-3 -3 54 54" aria-hidden="true">' + inner(name) + '</svg>' : ''; };
window.irisStickerG = function (name) { defs(); return inner(name); }; // для вставки в другой svg (поле 48×48)
function rng(seed) { return function () { seed = (seed + 0x6D2B79F5) | 0; var t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function stroke(x0, y0, x1, y1, w, bend, col, op) {
var dx = x1 - x0, dy = y1 - y0, L = Math.sqrt(dx * dx + dy * dy) || 1, nx = -dy / L, ny = dx / L, cx = (x0 + x1) / 2 + nx * bend, cy = (y0 + y1) / 2 + ny * bend, w1 = w * 0.12, wm = w * 0.62;
var f = function (v) { return v.toFixed(1); };
return '<path d="M' + f(x0 + nx * w) + ' ' + f(y0 + ny * w) + 'Q' + f(cx + nx * wm) + ' ' + f(cy + ny * wm) + ' ' + f(x1 + nx * w1) + ' ' + f(y1 + ny * w1) + 'L' + f(x1 - nx * w1) + ' ' + f(y1 - ny * w1) +
'Q' + f(cx - nx * wm) + ' ' + f(cy - ny * wm) + ' ' + f(x0 - nx * w) + ' ' + f(y0 - ny * w) + 'Z" fill="' + col + '"' + (op < 1 ? ' fill-opacity="' + op + '"' : '') + '/>';
}
var TOP = 12, BOT = 216;
function treeHalf(y) { var t = (y - TOP) / (BOT - TOP); return t < 0 ? 0 : 4 + 90 * Math.pow(Math.min(1, t), 0.92) * (0.93 + 0.07 * Math.sin(t * 11)); }
window.irisTreeHalf = treeHalf;
window.irisTree = function (dense) {
defs();
var r = rng(20261224), h = '', icon = dense === 'icon', N = icon ? 12 : 36, PAL = ['#334f3a', '#3f5c44', '#4d6b4e', '#5c7a59', '#6d8b66', '#819e76', '#9ab38b', '#b2c5a0'];
var pick = function (a, b) { return PAL[a + Math.floor(r() * (b - a + 1))]; };
h += stroke(100, BOT - 10, 100, TOP + 8, 4.5, 0, '#334f3a', 0.9);
[[0, 1, 0.78, 1.08, 1.15, 0.95], [1, 3, 0.6, 0.98, 1, 0.92], [2, 5, 0.38, 0.8, 0.85, 0.9], [4, 7, 0.14, 0.5, 0.7, 0.88]].forEach(function (L, li) {
for (var i = 0; i <= N; i++) {
var t = i / N, y = TOP + 10 + t * (BOT - TOP - 14), w = treeHalf(y), n = icon ? 1 : 2 + (li < 2 ? 1 : 0);
for (var s = -1; s <= 1; s += 2) for (var k = 0; k < n; k++) {
var len = L[2] + r() * (L[3] - L[2]), x0 = 100 + s * r() * 4 * len, y0 = y - 3 + r() * 6;
var x1 = 100 + s * w * len, y1 = y0 + (3 + t * 16) * len + r() * 8 - (t < 0.15 ? 4 : 0);
h += stroke(x0, y0, x1, y1, (1.8 + t * 4.2) * L[4], s * (2 + r() * 6), pick(L[0], L[1]), L[5]);
if (!icon) for (var q = 0; q < (li < 3 ? 3 : 1); q++) { // пушистые веточки-иголки
var u = 0.35 + r() * 0.6, xm = x0 + (x1 - x0) * u, ym = y0 + (y1 - y0) * u, dd = 4 + r() * 9 * (0.6 + t);
h += stroke(xm, ym, xm + s * dd * (0.4 + r() * 0.8), ym + dd * (0.3 + r() * 0.7), 0.9 + t * 1.8, s * (1 + r() * 3), pick(Math.min(7, L[0] + 1), Math.min(7, L[1] + 2)), 0.82);
}
}
}
});
if (!icon) for (var b2 = 0; b2 < 26; b2++) { // нижние ветки свисают
var xb = 100 + (r() * 2 - 1) * treeHalf(BOT) * 0.95, yb = BOT - 18 + r() * 8;
h += stroke(xb, yb, xb + (xb - 100) * 0.12 + (r() - 0.5) * 8, yb + 8 + r() * 9, 2 + r() * 2, (r() - 0.5) * 5, pick(1, 4), 0.85);
}
for (var j = 0; j < 7; j++) h += stroke(100 + (r() - 0.5) * 3, TOP + 22, 100 + (r() - 0.5) * 7, TOP - 4 + r() * 10, 2.2, (r() - 0.5) * 4, pick(2, 5), 0.9);
var lights = '';
if (dense !== 'icon') {
[44, 72, 102, 134, 166, 196].forEach(function (y, k) {
var w = treeHalf(y) * 0.86, sag = 7 + k * 2, n = 5 + k * 2, d = '';
for (var q = 0; q <= n; q++) {
var u = q / n, x = 100 - w + 2 * w * u, yy = y + sag * Math.sin(Math.PI * u) - (k % 2 ? 6 : -2) * (u - 0.5);
d += (q ? 'L' : 'M') + x.toFixed(1) + ' ' + yy.toFixed(1);
lights += (q % 3 === 1 ? '<path class="nyt-light st" d="M' + x.toFixed(1) + ' ' + (yy - 2.6).toFixed(1) + 'l.7 1.9 1.9.7-1.9.7-.7 1.9-.7-1.9-1.9-.7 1.9-.7z"' : '<circle class="nyt-light" cx="' + x.toFixed(1) + '" cy="' + yy.toFixed(1) + '" r="1.35"') + ' style="--d:' + ((q * 0.37 + k * 0.23) % 1.6).toFixed(2) + 's"/>';
}
lights = '<path class="nyt-wire" d="' + d + '"/>' + lights;
});
}
return '<g filter="url(#nyf-stkt)"><g filter="url(#nyf-wct)">' + h + '</g></g><g class="nyt-lights">' + lights + '</g>';
};
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', defs); else defs();
})();
(function () {
'use strict';
var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var A = null;
try { A = JSON.parse(($('#iris-advent') || {}).textContent || 'null'); } catch (_) { }
if (!A || !window.irisSticker) return;
var C = window.__irisCore || null, STK = window.irisSticker;
function on() { return !!(window.irisAdvent && window.irisAdvent.ny && window.irisAdvent.ny()); }
function st() { try { return C ? C.state() : {}; } catch (_) { return {}; } }
function isStudent() { var s = st(); return !!C && s.role !== 'teacher' && !document.body.classList.contains('teacher-access') && s.profile && s.profile !== 'teacher'; }
function me() { return st().profile || 'guest'; }
function shuffle(a) { return a.map(function (x) { return [Math.random(), x]; }).sort(function (p, q) { return p[0] - q[0]; }).map(function (x) { return x[1]; }); }
function speak(t) {
t = String(t).replace(/___/g, '…');
if (window.irisSpeak) { try { window.irisSpeak(t); return; } catch (_) { } }
try { var u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; speechSynthesis.cancel(); speechSynthesis.speak(u); } catch (_) { }
}
function calm() { return window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches; }
function shake(el) { el.classList.remove('ny-shake'); void el.offsetWidth; el.classList.add('ny-shake'); }
var COL = ['#b3262f', '#d9a441', '#fff7ec', '#6d9ac9', '#5f7d5a', '#c9a35e'];
function sparkle(el, n) {
if (calm()) return;
var r = el.getBoundingClientRect(), box = document.createElement('div'), h = '';
box.className = 'ny-spark'; box.style.left = (r.left + r.width / 2) + 'px'; box.style.top = (r.top + r.height / 2) + 'px';
for (var i = 0; i < n; i++) { var a = Math.random() * 6.283, d = 30 + Math.random() * 70; h += '<i style="--x:' + Math.round(Math.cos(a) * d) + 'px;--y:' + Math.round(Math.sin(a) * d) + 'px;--c:' + COL[i % COL.length] + '"></i>'; }
box.innerHTML = h; document.body.appendChild(box);
setTimeout(function () { box.remove(); }, 1000);
}
var sayBtn = function (t) { return '<button type="button" class="ny-say" data-ny-say="' + esc(t) + '" aria-label="Послушать">🔊</button>'; };
function scores() {
var s = null;
if (isStudent()) { var f = C.profile().fields['iris-nygames']; s = f && f.nyg; }
if (!s) { try { s = JSON.parse(localStorage.getItem('iris-nyg:' + me()) || 'null'); } catch (_) { } }
return s && typeof s === 'object' ? s : {};
}
function record(key, game, stars) {
var s = scores(), k = key + '|' + game, best = !s[k] || stars > s[k];
if (best) s[k] = stars;
try { localStorage.setItem('iris-nyg:' + me(), JSON.stringify(s)); } catch (_) { }
if (best && isStudent()) {
var sum = 0;
Object.keys(s).forEach(function (x) { sum += s[x]; });
C.profile().fields['iris-nygames'] = { value: '🎄 Новогодние игры: сыграно ' + Object.keys(s).length + ', ★ ' + sum, status: '', attempted: false, revealed: false, earned: false, nyg: s };
try { C.save(); } catch (_) { }
}
return best;
}
function starLine(n) { var h = ''; for (var i = 1; i <= 3; i++) h += i <= n ? '★' : '☆'; return h; }
function showBest(card) {
var b = scores()[card._ctx.key + '|' + card.getAttribute('data-nyg')], el = $('.game-best', card);
if (el) el.textContent = b ? '🏆 Лучший результат: ' + starLine(b) : '';
}
function finish(card, where, html, stars, best) {
where.innerHTML = '<div class="game-done ny-done"><div class="game-stars" aria-label="' + stars + ' из 3 звёзд">' + [1, 2, 3].map(function (n) { return '<span class="' + (n <= stars ? 'on' : '') + '" style="--d:' + n * 0.15 + 's">★</span>'; }).join('') + '</div>' +
html + (best ? '<br>Это ваш лучший результат!' : '') + '</div>';
var b = $('.game-start', card);
b.textContent = '↺ Ещё раз'; b.hidden = false;
showBest(card);
if (stars >= 2) sparkle(where, 20);
}
var starsBy = function (err, n) { return err === 0 ? 3 : err <= Math.max(2, Math.round(n / 4)) ? 2 : 1; };
var ORN = ['ball', 'stripe', 'ornate', 'bow', 'cane', 'bell', 'gingerbread', 'star'];
function treeSvg() {
return '<svg class="nyt-tree" viewBox="-6 -10 212 262" role="img" aria-label="Ёлка">' + window.irisTree() + '<g class="nyt-orns"></g>' +
'<g class="nyt-top"><g transform="translate(100 4) scale(.62) translate(-24 -22)">' + window.irisStickerG('star') + '</g></g></svg>';
}
function hang(svg, x, y, type, word, drop) {
var g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
g.setAttribute('transform', 'translate(' + x + ' ' + y + ')');
g.innerHTML = '<title>' + esc(word) + '</title><g class="nyt-orn' + (drop ? ' drop' : '') + '"><g transform="scale(.42) translate(-24 -10)">' + window.irisStickerG(type) + '</g></g>';
$('.nyt-orns', svg).appendChild(g);
}
function treeKey(card) { return 'iris-nytree:' + me() + ':' + card._ctx.key; }
function savedTree(card) { try { return JSON.parse(localStorage.getItem(treeKey(card)) || 'null'); } catch (_) { return null; } }
function showSaved(card) { // уже наряженная ёлка видна в карточке до новой игры
var t = savedTree(card), area = $('.game-area', card);
if (!t || !t.length || area.children.length) return;
area.innerHTML = '<div class="nyt nyt-mine"><div class="nyt-stage">' + treeSvg() + '</div><p class="nyt-cap">Ваша ёлка ✨</p></div>';
var svg = $('svg', area);
t.forEach(function (o) { hang(svg, o[0], o[1], ORN.indexOf(o[2]) >= 0 ? o[2] : 'ball', o[3]); });
svg.classList.add('lit');
}
function playTree(card) {
var ctx = card._ctx, area = $('.game-area', card), set = shuffle(ctx.words).slice(0, Math.min(8, ctx.words.length)), i = 0, err = 0, hand = null, placed = [];
area.innerHTML = '<div class="nyt"><div class="nyt-stage">' + treeSvg() + '</div><div class="nyt-side"><div class="nyt-q" aria-live="polite"></div><div class="nyt-opts"></div><div class="nyt-tip"></div></div></div>';
var svg = $('svg', area), stage = $('.nyt-stage', area), q = $('.nyt-q', area), opts = $('.nyt-opts', area), tip = $('.nyt-tip', area);
function ask() {
if (i >= set.length) return done();
var w = set[i], others = shuffle(ctx.words.filter(function (x) { return x.w !== w.w; })).slice(0, 2), ch = shuffle([w].concat(others));
q.innerHTML = '<small>Игрушка ' + (i + 1) + ' из ' + set.length + '</small><b>' + esc(w.ru) + '</b>';
opts.innerHTML = ch.map(function (c, j) { var o = ORN[(i * 3 + j) % ORN.length]; return '<button type="button" class="nyt-opt" data-w="' + esc(c.w) + '" data-o="' + o + '">' + STK(o) + '<span>' + esc(c.w) + '</span></button>'; }).join('');
tip.innerHTML = '';
}
function put(x, y) {
y = Math.max(40, Math.min(200, y));
var hw = Math.max(0, window.irisTreeHalf(y) * 0.82 - 6);
x = Math.max(100 - hw, Math.min(100 + hw, x));
hang(svg, x, y, hand.o, hand.w, true);
placed.push([Math.round(x), Math.round(y), hand.o, hand.w]);
hand = null; i++; stage.classList.remove('hang');
setTimeout(ask, 350);
}
opts.onclick = function (e) {
var b = e.target.closest('.nyt-opt');
if (!b || hand || b.disabled) return;
if (b.getAttribute('data-w') === set[i].w) {
speak(set[i].w);
hand = { w: set[i].w, o: b.getAttribute('data-o') };
$$('.nyt-opt', opts).forEach(function (x) { x.disabled = true; if (x !== b) x.classList.add('off'); });
b.classList.add('ok');
stage.classList.add('hang');
tip.innerHTML = 'Верно! 🎉 Теперь нажмите на ёлку — туда, где повесить игрушку.<button type="button" class="nyt-auto">Повесить куда-нибудь</button>';
} else { err++; b.classList.add('bad'); shake(b); }
};
tip.onclick = function (e) { // для клавиатуры: игрушка сама находит место
if (!hand || !e.target.closest('.nyt-auto')) return;
var y = 50 + Math.random() * 140; put(100 + (Math.random() * 2 - 1) * window.irisTreeHalf(y), y);
};
svg.onclick = function (e) {
if (!hand) return;
var r = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal;
put(vb.x + (e.clientX - r.left) / r.width * vb.width, vb.y + (e.clientY - r.top) / r.height * vb.height);
};
function done() {
svg.classList.add('lit');
try { localStorage.setItem(treeKey(card), JSON.stringify(placed)); } catch (_) { }
var stars = starsBy(err, set.length), best = record(ctx.key, 'tree', stars);
speak('Merry Christmas and Happy New Year!');
finish(card, $('.nyt-side', area), '🎄 Ёлка наряжена! Ошибок: <b>' + err + '</b>', stars, best);
}
ask();
}
var GIFTS = ['gift', 'giftgreen', 'giftcream'];
function playSack(card) {
var ctx = card._ctx, area = $('.game-area', card), set = shuffle(ctx.words).slice(0, Math.min(6, ctx.words.length)), i = 0, err = 0, got = 0, miss = 0, busy = false;
area.innerHTML = '<div class="nys"><div class="nys-top"><button type="button" class="nys-say">🔊 Послушать ещё раз</button><span class="nys-n"></span></div>' +
'<div class="nys-hint" aria-live="polite"></div><div class="nys-gifts"></div><div class="nys-sack">' + STK('sack') + '<b>0</b></div></div>';
var gifts = $('.nys-gifts', area), hint = $('.nys-hint', area), sack = $('.nys-sack', area);
function ask() {
if (i >= set.length) return done();
var w = set[i], ch = shuffle([w].concat(shuffle(ctx.words.filter(function (x) { return x.w !== w.w; })).slice(0, 3)));
miss = 0; busy = false; hint.textContent = '';
$('.nys-n', area).textContent = 'Подарок ' + (i + 1) + ' из ' + set.length;
gifts.innerHTML = ch.map(function (c, j) { return '<button type="button" class="nys-gift" data-w="' + esc(c.w) + '" style="--d:' + j * 0.08 + 's">' + STK(GIFTS[(i + j) % GIFTS.length]) + '<span>' + esc(c.w) + '</span></button>'; }).join('');
setTimeout(function () { speak(w.w); }, 300);
}
$('.nys-say', area).onclick = function () { if (i < set.length) speak(set[i].w); };
gifts.onclick = function (e) {
var b = e.target.closest('.nys-gift');
if (!b || busy || b.disabled) return;
if (b.getAttribute('data-w') === set[i].w) {
busy = true;
var r = b.getBoundingClientRect(), s = sack.getBoundingClientRect();
b.style.setProperty('--dx', (s.left + s.width / 2 - r.left - r.width / 2) + 'px');
b.style.setProperty('--dy', (s.top + s.height / 3 - r.top - r.height / 2) + 'px');
b.classList.add('fly');
$$('.nys-gift', gifts).forEach(function (x) { if (x !== b) x.classList.add('off'); });
setTimeout(function () { got++; $('b', sack).textContent = got; sack.classList.remove('bump'); void sack.offsetWidth; sack.classList.add('bump'); i++; ask(); }, calm() ? 150 : 650);
} else {
err++; miss++; b.disabled = true; b.classList.add('bad'); shake(b);
if (miss === 1) hint.innerHTML = 'Подсказка: это «' + esc(set[i].ru) + '»';
speak(set[i].w);
}
};
function done() {
var stars = starsBy(err, set.length), best = record(ctx.key, 'sack', stars);
finish(card, gifts, '🎅 Все подарки в мешке! Ошибок: <b>' + err + '</b>', stars, best);
hint.textContent = ''; $('.nys-say', area).hidden = true; $('.nys-n', area).textContent = '';
}
ask();
}
function playLights(card) {
var ctx = card._ctx, area = $('.game-area', card), set = shuffle(ctx.sents).slice(0, Math.min(4, ctx.sents.length)), i = 0, err = 0, pos = 0, toks = [];
area.innerHTML = '<div class="nyl"><div class="nyl-n"></div><div class="nyl-wire"></div><div class="nyl-chips"></div></div>';
var wire = $('.nyl-wire', area), chips = $('.nyl-chips', area);
function ask() {
if (i >= set.length) return done();
toks = set[i].split(/\s+/); pos = 0;
$('.nyl-n', area).textContent = 'Гирлянда ' + (i + 1) + ' из ' + set.length + ' · нажимайте слова по порядку';
wire.className = 'nyl-wire';
wire.innerHTML = '<span class="nyl-end">' + STK('bow') + '</span>' + toks.map(function (_, j) {
return '<span class="nyl-slot" style="--c:' + ['#d9443f', '#e8b54a', '#6f9fc9', '#5f9a6b', '#d77aa0'][j % 5] + ';--d:' + (j % 4) * 0.3 + 's">' +
'<svg class="nyl-cord" viewBox="0 0 60 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0 4Q30 ' + (15 + (j % 3) * 2) + ' 60 4" vector-effect="non-scaling-stroke"/></svg><i></i>' +
'<svg class="nyl-bulb" viewBox="0 0 40 44" aria-hidden="true"><g filter="url(#nyf-stk)"><g filter="url(#nyf-wc)"><rect x="15.5" y="3" width="9" height="8" rx="1.8" fill="#c9a35e"/><path d="M17 5h6" stroke="#9c7a3f" stroke-width="1.2"/>' +
'<path class="nyl-glass" d="M20 9.5c-9 7.5-9.5 22.5 0 30 9.5-7.5 9-22.5 0-30z"/><path d="M16 18c-1.8 3.5-1.8 8 0 11.5" stroke="#fff" stroke-opacity=".6" stroke-width="2.2" fill="none" stroke-linecap="round"/></g></g></svg><b></b></span>';
}).join('') + '<span class="nyl-end r">' + STK('bow') + '</span>';
chips.innerHTML = shuffle(toks.slice()).map(function (t) { return '<button type="button" class="nyl-chip">' + esc(t) + '</button>'; }).join('');
}
chips.onclick = function (e) {
var b = e.target.closest('.nyl-chip');
if (!b || b.disabled) return;
if (b.textContent === toks[pos]) {
var slot = $$('.nyl-slot', wire)[pos];
$('b', slot).textContent = toks[pos]; slot.classList.add('on');
b.disabled = true; b.classList.add('used'); pos++;
if (pos === toks.length) {
wire.classList.add('lit'); speak(set[i]);
$$('.nyl-chip', chips).forEach(function (x) { x.disabled = true; });
i++; setTimeout(ask, calm() ? 600 : 1500);
}
} else { err++; shake(b); }
};
function done() {
var stars = starsBy(err, set.length * 2), best = record(ctx.key, 'lights', stars);
finish(card, chips, '✨ Все гирлянды горят! Ошибок: <b>' + err + '</b>', stars, best);
$('.nyl-n', area).textContent = '';
}
ask();
}
var TAG = { mc: 'Multiple choice', tf: 'True or false', ok: 'Right or wrong?', gap: 'Fill in the blank' };
function lessonQuiz(ctx) {
var tf = [], gap = [], mc = [], one = ctx.words.filter(function (w) { return /^[A-Za-z'-]+$/.test(w.w); });
ctx.bad.forEach(function (b) { tf.push({ k: 'ok', q: b.b, o: ['Right ✓', 'Wrong ✗'], ok: 1, fix: b.r }); tf.push({ k: 'ok', q: b.r, o: ['Right ✓', 'Wrong ✗'], ok: 0 }); });
ctx.sents.forEach(function (s) {
for (var j = 0; j < one.length; j++) {
var re = new RegExp('\\b' + one[j].w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b', 'i');
if (re.test(s) && one.length >= 3) {
var o = shuffle([one[j].w].concat(shuffle(one.filter(function (x) { return x !== one[j]; })).slice(0, 2).map(function (x) { return x.w; })));
gap.push({ k: 'gap', q: s.replace(re, '___'), o: o, ok: o.indexOf(one[j].w), full: s });
break;
}
}
});
shuffle(ctx.words).slice(0, 3).forEach(function (w) {
var o = shuffle([w.w].concat(shuffle(ctx.words.filter(function (x) { return x.w !== w.w; })).slice(0, 2).map(function (x) { return x.w; })));
mc.push({ k: 'mc', q: 'How do you say «' + w.ru + '» in English?', o: o, ok: o.indexOf(w.w), say: w.w });
});
tf = shuffle(tf).slice(0, 3); gap = shuffle(gap).slice(0, 3);
return shuffle(tf.concat(gap, mc.slice(0, Math.max(2, 8 - tf.length - gap.length))));
}
function playQuiz(card) {
var ctx = card._ctx, area = $('.game-area', card), set = ctx.quiz ? shuffle(ctx.quiz.slice()) : lessonQuiz(ctx), i = 0, err = 0, right = 0;
area.innerHTML = '<div class="nyq"><div class="nyq-board"><span class="nyq-hang l">' + STK('ball') + '</span><span class="nyq-hang r">' + STK('stripe') + '</span>' +
'<span class="nyq-tag"></span><span class="nyq-n"></span><p class="nyq-q"></p><div class="nyq-opts"></div><div class="nyq-fb" aria-live="polite"></div></div></div>';
var tag = $('.nyq-tag', area), q = $('.nyq-q', area), opts = $('.nyq-opts', area), fb = $('.nyq-fb', area), board = $('.nyq-board', area);
function ask() {
if (i >= set.length) return done();
var x = set[i];
tag.textContent = TAG[x.k] || 'Quiz'; $('.nyq-n', area).textContent = (i + 1) + ' / ' + set.length;
q.innerHTML = (x.k === 'ok' ? '<small>Is this sentence right?</small>' : '') + esc(x.q).replace('___', '<span class="nyq-gap">?</span>') + (x.k === 'mc' && x.say ? '' : ' ' + sayBtn(x.q));
opts.className = 'nyq-opts k-' + x.k + (x.p ? ' pics' : '');
opts.innerHTML = x.o.map(function (o, j) {
return '<button type="button" class="nyq-opt" data-i="' + j + '"><i class="nyq-l">' + 'abcd'.charAt(j) + '</i>' + (x.p && x.p[j] ? STK(x.p[j]) : '') + '<span>' + esc(o) + '</span></button>';
}).join('');
fb.innerHTML = '';
}
opts.onclick = function (e) {
var b = e.target.closest('.nyq-opt');
if (!b || b.disabled) return;
var x = set[i], j = Number(b.getAttribute('data-i')), good = j === x.ok;
$$('.nyq-opt', opts).forEach(function (o, k) { o.disabled = true; if (k === x.ok) o.classList.add('ok'); });
if (good) { right++; b.classList.add('ok'); sparkle(b, 10); } else { err++; b.classList.add('bad'); shake(b); }
if (x.k === 'gap') { q.innerHTML = esc(x.q).replace('___', '<span class="nyq-gap ok">' + esc(x.o[x.ok]) + '</span>'); speak(x.full || x.q.replace('___', x.o[x.ok])); }
else if (x.k === 'mc' && x.say) speak(x.say);
fb.innerHTML = (good ? '✅ Верно!' : '❌ Не совсем.' + (x.fix ? ' Правильно: <b>' + esc(x.fix) + '</b>' : ' Верный ответ — зелёный.')) +
'<button type="button" class="nyq-next">' + (i + 1 < set.length ? 'Дальше →' : 'Итог ★') + '</button>';
};
fb.onclick = function (e) { if (e.target.closest('.nyq-next')) { i++; ask(); } };
function done() {
var stars = starsBy(err, set.length), best = record(ctx.key, 'quiz', stars);
board.classList.add('end');
tag.textContent = 'Your score'; $('.nyq-n', area).textContent = '';
q.innerHTML = right + ' / ' + set.length + (right === set.length ? ' — perfect!' : right * 2 >= set.length ? ' — well done!' : ' — good try!');
opts.className = 'nyq-opts'; fb.innerHTML = '';
finish(card, opts, '🎓 Викторина пройдена! Верных ответов: <b>' + right + '</b> из ' + set.length, stars, best);
}
ask();
}
function playMystery(card) {
var M = A.mystery, area = $('.game-area', card), c = 0, err = 0, out = {};
area.innerHTML = '<div class="nym"><div class="nym-head"><small>A Christmas mystery</small><h3>' + esc(M.title) + '</h3>' +
'<p>' + esc(M.intro[0]) + ' ' + sayBtn(M.intro[0]) + '</p><p class="nym-ru">' + esc(M.intro[1]) + '</p>' +
'<button type="button" class="nym-tr" aria-pressed="false">Показать перевод</button></div><div class="nym-clue" aria-live="polite"></div>' +
'<div class="nym-who">' + M.who.map(function (w) {
return '<button type="button" class="nym-g" data-id="' + w.id + '"><span class="nym-pic">' + STK(w.pic) + '</span><b>' + esc(w.name) + '</b><span class="nym-en">' + esc(w.en) + '</span><span class="nym-ru">' + esc(w.ru) + '</span><i class="nym-x">NOT ME</i></button>';
}).join('') + '</div><div class="nym-fb" aria-live="polite"></div></div>';
var root = $('.nym', area), clue = $('.nym-clue', area), fb = $('.nym-fb', area);
$('.nym-tr', area).onclick = function (e) { var on2 = root.classList.toggle('ru'); e.currentTarget.textContent = on2 ? 'Скрыть перевод' : 'Показать перевод'; e.currentTarget.setAttribute('aria-pressed', on2 ? 'true' : 'false'); };
function showClue() {
if (c >= M.clues.length) return solve();
var k = M.clues[c];
clue.innerHTML = '<span class="nym-pin">' + STK('magnifier') + '</span><b>Clue ' + (c + 1) + ' of ' + M.clues.length + '</b><p>' + esc(k.en) + ' ' + sayBtn(k.en) + '</p><p class="nym-ru">' + esc(k.ru) + '</p>' +
'<small>Tap the guests who can\'t be the thief · Нажмите на гостей, которые не могут быть вором</small>';
clue.classList.remove('pop'); void clue.offsetWidth; clue.classList.add('pop');
}
$('.nym-who', area).onclick = function (e) {
var g = e.target.closest('.nym-g');
if (!g || c >= M.clues.length || g.classList.contains('out')) return;
var id = g.getAttribute('data-id'), k = M.clues[c];
if (k.x.indexOf(id) >= 0) {
out[id] = 1; g.classList.add('out'); fb.textContent = '';
if (k.x.every(function (x) { return out[x]; })) { c++; setTimeout(showClue, 500); }
} else { err++; shake(g); fb.innerHTML = 'Hmm… This guest fits the clue. Read it again! · Этот гость подходит под улику — прочитайте ещё раз.'; }
};
function solve() {
var t = $('.nym-g[data-id="' + M.thief + '"]', area);
if (t) { t.classList.add('thief'); sparkle(t, 24); }
clue.innerHTML = '<span class="nym-pin">' + STK('star') + '</span><b>Case closed!</b><p>' + esc(M.end[0]) + ' ' + sayBtn(M.end[0]) + '</p><p class="nym-ru">' + esc(M.end[1]) + '</p>';
speak(M.end[0]);
var stars = starsBy(err, 5), best = record('advent', 'mystery', stars);
finish(card, fb, '🔎 Дело раскрыто! Ошибок: <b>' + err + '</b>', stars, best);
}
showClue();
}
var GAMES = [
['tree', function () { return '<svg viewBox="0 0 200 250" aria-hidden="true">' + window.irisTree('icon') + '</svg>'; }, 'Decorate the tree', 'Нарядим ёлку', 'Choose the right word and hang the toy on the tree! · Выберите игрушку с нужным словом и повесьте её на ёлку.', playTree],
['sack', function () { return STK('gift'); }, "Santa's sack", 'Мешок Деда Мороза', 'Listen to the word and catch the right present. · Послушайте слово и поймайте нужный подарок — он полетит в мешок.', playSack],
['lights', function () { return STK('lights'); }, 'Fairy lights', 'Гирлянда', 'Tap the words in the right order and the lights come on. · Соберите предложение по порядку — и гирлянда загорится.', playLights],
['quiz', function () { return STK('stripe'); }, 'Christmas Quiz', 'Новогодняя викторина', 'Choose, decide «right or wrong» and fill in the gaps. · Выбирайте ответ, решайте «верно или нет» и вставляйте слова.', playQuiz],
['mystery', function () { return STK('magnifier'); }, 'Who took the star?', 'Детектив', 'The golden star has gone! Read about the guests, follow the clues and find the thief. · Пропала звезда! Читайте о гостях, следуйте уликам и найдите вора.', playMystery]
];
function cards(ctx) {
return GAMES.filter(function (g) {
if (g[0] === 'lights') return ctx.sents.length >= 2;
if (g[0] === 'quiz') return ctx.quiz ? ctx.quiz.length > 0 : ctx.bad.length + ctx.sents.length >= 2;
if (g[0] === 'mystery') return !!ctx.mystery;
return true;
}).map(function (g) {
return '<div class="game-card ny-card" data-nyg="' + g[0] + '"><div class="game-head"><span class="game-ico" aria-hidden="true">' + g[1]() + '</span><div><b>' + g[2] + '</b><small>' + g[3] + '</small></div></div>' +
'<p class="game-how">' + g[4] + '</p><div class="game-area"></div><div class="game-actions"><button class="ui-btn game-start" type="button">▶ Играть</button><span class="game-best"></span></div></div>';
}).join('');
}
function bind(box, ctx) {
$$('.ny-card', box).forEach(function (card) {
card._ctx = ctx;
var g = card.getAttribute('data-nyg'), play = GAMES.filter(function (x) { return x[0] === g; })[0][5];
showBest(card);
if (g === 'tree') showSaved(card);
$('.game-start', card).onclick = function (e) {
e.currentTarget.hidden = true;
$$('.game-card.playing').forEach(function (c) { if (c !== card) c.classList.remove('playing'); });
card.classList.add('playing');
play(card);
if (card.getBoundingClientRect().top < 0) card.scrollIntoView({ block: 'start', behavior: 'smooth' });
};
});
}
function hero(lesson) {
return '<div class="ny-hero"><span class="ny-hero-c l">' + STK('mistletoe') + '</span><span class="ny-hero-c r">' + STK('wreath') + '</span>' +
'<div class="ny-hero-pics" aria-hidden="true">' + ['bow', 'hat', 'cocoa', 'sweater', 'stocking'].map(function (n) { return STK(n); }).join('') + '</div>' +
'<div class="ny-hero-txt"><small>Только до 10 января</small><b>Winter Games</b><span>' + (lesson ? 'Новогодние игры со словами этого урока: нарядите ёлку, соберите подарки, зажгите гирлянду и пройдите викторину.' :
'Нарядите ёлку, соберите подарки, зажгите гирлянду, пройдите викторину и раскройте новогоднее дело!') + '</span></div></div>';
}
function sentencesOf(cs) {
var out = [];
(cs.ok || []).forEach(function (t) { out.push(String(t)); });
(cs.bad || []).forEach(function (x) { if (x && x.r) out.push(String(x.r)); });
return out.filter(function (t) { var n = t.split(/\s+/).length; return n >= 3 && n <= 10; });
}
function lessons() {
$$('.games[data-game-words]').forEach(function (box) {
var have = box.previousElementSibling && box.previousElementSibling.classList.contains('ny-games-wrap') ? box.previousElementSibling : null;
if (!on()) { if (have) have.remove(); return; }
if (have) return;
var w = [], cs = {};
try { w = JSON.parse(box.getAttribute('data-game-words') || '[]'); } catch (_) { }
try { cs = JSON.parse(box.getAttribute('data-game-case') || '{}') || {}; } catch (_) { }
var words = w.filter(function (x) { return x && x.w && (x.ru || x.d); }).map(function (x) { return { w: x.w, ru: x.ru || x.d }; });
if (words.length < 4) return;
var ctx = { key: box.getAttribute('data-lesson') || 'lesson', words: words, sents: sentencesOf(cs), bad: (cs.bad || []).filter(function (x) { return x && x.b && x.r; }) };
var wrap = document.createElement('div');
wrap.className = 'ny-games-wrap';
wrap.innerHTML = hero(true) + '<div class="ny-games">' + cards(ctx) + '</div>';
box.parentNode.insertBefore(wrap, box);
bind(wrap, ctx);
});
}
function openPanel() {
var ov = $('#iris-adv');
if (!ov) return;
var ctx = { key: 'advent', words: A.words || [], sents: A.sent || [], bad: [], quiz: A.quiz || [], mystery: A.mystery || null };
var c = document.createElement('div');
c.className = 'adv-card-wrap nyg-wrap';
c.innerHTML = '<div class="nyg-panel" role="document"><button type="button" class="adv-x" data-adv-card-close aria-label="Закрыть">✕</button>' + hero(false) + '<div class="ny-games">' + cards(ctx) + '</div></div>';
ov.appendChild(c);
bind(c, ctx);
requestAnimationFrame(function () { c.classList.add('in'); });
}
document.addEventListener('click', function (e) {
var t = e.target, x;
if (!t || !t.closest) return;
if (t.closest('[data-nyg-open]')) openPanel();
else if ((x = t.closest('[data-ny-say]'))) speak(x.getAttribute('data-ny-say'));
});
window.irisNyGames = { lessons: lessons, open: openPanel };
function boot() {
lessons();
window.addEventListener('hashchange', function () { setTimeout(lessons, 100); });
setInterval(lessons, 60000);
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
(function () {
'use strict';
var C = window.__irisCore;
if (!C) return;
var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];
var isTeacher = function () { var st = C.state(); return st.role === 'teacher' || document.body.classList.contains('teacher-access'); };
var isStudent = function () { var st = C.state(); return !isTeacher() && st.profile && st.profile !== 'teacher'; };
var G = null;
try { G = JSON.parse(($('#iris-greet') || {}).textContent || 'null'); } catch (_) { }
var preview = '';
try {
var q = (location.search.match(/[?&]bday=([^&#]+)/) || [])[1];
if (q === 'off') sessionStorage.removeItem('iris-bday-preview');
else if (q && /^\d{2}-\d{2}$/.test(q)) sessionStorage.setItem('iris-bday-preview', q);
preview = sessionStorage.getItem('iris-bday-preview') || '';
} catch (_) { }
function pad(n) { return ('0' + n).slice(-2); }
function todayMD() { var d = new Date(); return preview || pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
function mdLabel(md) { var p = String(md || '').split('-'); return Number(p[1]) + ' ' + MONTHS[Number(p[0]) - 1]; }
function bday() { var f = C.profile().fields['iris-bday']; return f && /^\d{2}-\d{2}$/.test(f.bd || '') ? f.bd : ''; }
function setBday(md) {
var p = C.profile();
if (md) p.fields['iris-bday'] = { bd: md, at: Date.now() }; else delete p.fields['iris-bday'];
try { C.save(); } catch (_) { }
try { if (window.__irisResync) window.__irisResync(); } catch (_) { }
}
function myName() {
var n = (($('#access-name') || {}).textContent || '').replace(/\s*\(.*\)$/, '').replace(/\s+[А-ЯЁA-Z]\.$/, '').trim();
return n;
}
var enc = new TextEncoder();
function b64e(buf) { var s = '', b = new Uint8Array(buf); for (var i = 0; i < b.length; i++) s += String.fromCharCode(b[i]); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
function b64d(s) { s = s.replace(/-/g, '+').replace(/_/g, '/'); while (s.length % 4) s += '='; var r = atob(s), b = new Uint8Array(r.length); for (var i = 0; i < r.length; i++) b[i] = r.charCodeAt(i); return b; }
function sha(t) { return crypto.subtle.digest('SHA-256', enc.encode(t)); }
function token() { try { var s = JSON.parse(localStorage.getItem('iris-access-v1') || 'null'); return s && s.t || ''; } catch (_) { return ''; } }
var personalP = null;
function personal() {
if (personalP) return personalP;
var t = token();
if (!G || !G.g || !t || !window.crypto || !crypto.subtle) return Promise.resolve([]);
personalP = sha('iris-kid:' + t).then(function (h) {
var box = G.g[b64e(h).slice(0, 16)];
if (!box) return [];
return sha('iris-content:' + t).then(function (k) { return crypto.subtle.importKey('raw', k, 'AES-GCM', false, ['decrypt']); })
.then(function (key) { return crypto.subtle.decrypt({ name: 'AES-GCM', iv: b64d(box.iv) }, key, b64d(box.ct)); })
.then(function (pt) { var x = JSON.parse(new TextDecoder().decode(pt)); return x && x.items || []; });
}).catch(function () { return []; });
return personalP;
}
function todays() {
var md = todayMD();
return personal().then(function (items) {
var it = items.filter(function (x) { return x.md === md; })[0];
if (it) return it;
if (bday() === md) {
var n = myName();
return {
md: md, title: 'Happy Birthday' + (n ? ', ' + n : '') + '!',
en: 'Happy birthday! We wish you a wonderful year full of joy, kind people and new discoveries. May English feel easier and more fun every day. Enjoy your special day!',
ru: 'С днём рождения! Желаем чудесного года — радостного, с добрыми людьми рядом и новыми открытиями. Пусть английский с каждым днём даётся легче и веселее. Хорошего праздника!',
from: 'Iris School'
};
}
return null;
});
}
function close(id) { var m = $('#' + id); if (m) m.hidden = true; if (!$$('.irv').some(function (x) { return !x.hidden; })) document.body.classList.remove('irv-open'); }
function modal(id, html) {
var m = $('#' + id);
if (!m) {
m = document.createElement('div');
m.id = id;
m.className = 'irv iris-modal';
m.setAttribute('role', 'dialog');
m.setAttribute('aria-modal', 'true');
document.body.appendChild(m);
m.addEventListener('click', function (e) { if (e.target === m || e.target.closest('.irv-close')) { close(id); stopConfetti(); } });
}
m.innerHTML = '<div class="irv-card">' + html + '</div>';
m.hidden = false;
document.body.classList.add('irv-open');
return m;
}
function openPicker() {
var cur = bday(), cm = cur ? Number(cur.slice(0, 2)) : 0, cd = cur ? Number(cur.slice(3)) : 0, d, opts = '<option value="">день</option>';
for (d = 1; d <= 31; d++) opts += '<option value="' + d + '"' + (d === cd ? ' selected' : '') + '>' + d + '</option>';
var mo = '<option value="">месяц</option>' + MONTHS.map(function (x, i) { return '<option value="' + (i + 1) + '"' + (i + 1 === cm ? ' selected' : '') + '>' + x + '</option>'; }).join('');
var m = modal('iris-bday', '<div class="irv-top"><div><div class="kicker">ДЕНЬ РОЖДЕНИЯ</div><h2>🎂 Когда у вас день рождения?</h2></div><button type="button" class="icon-btn irv-close" aria-label="Закрыть">✕</button></div>' +
'<p class="irv-sub">В этот день платформа вас поздравит. Год не нужен — только день и месяц.</p>' +
'<div class="bd-pick"><select class="field bd-d" aria-label="День">' + opts + '</select><select class="field bd-m" aria-label="Месяц">' + mo + '</select></div>' +
'<p class="bd-err" aria-live="polite"></p><div class="irv-actions"><button type="button" class="ui-btn bd-save">Сохранить</button>' + (cur ? '<button type="button" class="ui-link bd-clear">Убрать дату</button>' : '') + '</div>');
if (!m._wired) {
m._wired = true;
m.addEventListener('click', function (e) {
var t = e.target;
if (t.closest('.bd-save')) {
var dd = Number($('.bd-d', m).value), mm = Number($('.bd-m', m).value), max = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mm - 1];
if (!dd || !mm) { $('.bd-err', m).textContent = 'Выберите день и месяц.'; return; }
if (dd > max) { $('.bd-err', m).textContent = 'В этом месяце нет ' + dd + '-го числа.'; return; }
setBday(pad(mm) + '-' + pad(dd));
close('iris-bday');
paint();
try { C.notify('🎂 Запомнили: ' + mdLabel(bday())); } catch (_) { }
check(true);
} else if (t.closest('.bd-clear')) {
setBday('');
close('iris-bday');
paint();
}
});
}
}
function say(t) { if (window.irisSpeak) window.irisSpeak(t); }
function openGreeting(g) {
var m = modal('iris-bday-card', '<div class="bd-card"><button type="button" class="icon-btn irv-close" aria-label="Закрыть">✕</button>' +
'<div class="bd-cake" aria-hidden="true">🎂</div><div class="kicker">' + esc(mdLabel(g.md)).toUpperCase() + '</div><h2>' + esc(g.title || 'Happy Birthday!') + '</h2>' +
'<p class="bd-en">' + esc(g.en || '') + '</p>' + (g.ru ? '<p class="bd-ru" hidden>' + esc(g.ru) + '</p>' : '') +
(g.from ? '<p class="bd-from">— ' + esc(g.from) + '</p>' : '') +
'<div class="bd-btns"><button type="button" class="ui-btn ghost bd-say">🔊 Послушать</button>' + (g.ru ? '<button type="button" class="ui-btn ghost bd-tr">Показать перевод</button>' : '') +
'<button type="button" class="ui-btn bd-ok">Спасибо! 🎉</button></div></div>');
m.classList.add('bd-modal');
m.onclick = function (e) {
var t = e.target;
if (t.closest('.bd-say')) say(g.en || '');
else if (t.closest('.bd-tr')) { var r = $('.bd-ru', m); r.hidden = !r.hidden; t.closest('.bd-tr').textContent = r.hidden ? 'Показать перевод' : 'Скрыть перевод'; }
else if (t.closest('.bd-ok')) { close('iris-bday-card'); stopConfetti(); }
};
confetti();
}
var cv = null, raf = 0;
function stopConfetti() { if (raf) cancelAnimationFrame(raf); raf = 0; if (cv) { cv.remove(); cv = null; } }
function confetti() {
stopConfetti();
try { if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return; } catch (_) { }
cv = document.createElement('canvas');
cv.className = 'bd-confetti';
cv.setAttribute('aria-hidden', 'true');
document.body.appendChild(cv);
var ctx = cv.getContext('2d'), W = cv.width = innerWidth, H = cv.height = innerHeight, cols = ['#e0457b', '#f2b134', '#4fb3a5', '#7b61c9', '#ff8a3d', '#3d8bff'], P = [], i, t0 = Date.now();
for (i = 0; i < 140; i++) P.push({ x: Math.random() * W, y: -20 - Math.random() * H * .6, r: 4 + Math.random() * 5, c: cols[i % cols.length], vy: 1.6 + Math.random() * 2.6, vx: -1 + Math.random() * 2, a: Math.random() * 6.28, va: -.15 + Math.random() * .3 });
(function step() {
if (!cv) return;
ctx.clearRect(0, 0, W, H);
var alive = 0, el = Date.now() - t0;
P.forEach(function (p) {
p.y += p.vy; p.x += p.vx + Math.sin(p.a) * .6; p.a += p.va;
if (p.y < H + 20) alive++;
ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.fillStyle = p.c; ctx.globalAlpha = el > 5000 ? Math.max(0, 1 - (el - 5000) / 1500) : 1;
ctx.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); ctx.restore();
});
if (alive && el < 6500) raf = requestAnimationFrame(step); else stopConfetti();
})();
}
var todayG = null;
function paint() {
var box = $('#iris-me');
if (!box || !isStudent()) return;
var tiles = $('.me-tiles', box);
if (!tiles) return;
var tile = $('.me-bday', tiles), cur = bday();
var html = '<span class="me-emo">🎂</span><span><b>' + (cur ? 'День рождения: ' + esc(mdLabel(cur)) : 'Мой день рождения') + '</b><small>' + (cur ? 'изменить' : 'укажите дату — в этот день будет сюрприз') + '</small></span>';
if (!tile) { tile = document.createElement('button'); tile.type = 'button'; tile.className = 'me-tile me-bday'; tiles.appendChild(tile); }
if (tile.innerHTML !== html) tile.innerHTML = html;
var home = $('#screen-home'), ban = home && $('#iris-bday-banner', home);
if (todayG && home) {
if (!ban) {
ban = document.createElement('button');
ban.type = 'button';
ban.id = 'iris-bday-banner';
ban.className = 'bd-banner';
var intro = $('.home-intro', home);
if (intro) intro.insertAdjacentElement('afterend', ban);
}
ban.innerHTML = '<span aria-hidden="true">🎉</span><span><b>' + esc(todayG.title || 'Happy Birthday!') + '</b><small>Для вас — поздравление. Нажмите, чтобы открыть</small></span>';
} else if (ban) ban.remove();
}
function check(auto) {
if (!isStudent()) return;
todays().then(function (g) {
todayG = g;
paint();
if (!g) return;
var key = 'iris-bday-seen:' + C.state().profile + ':' + new Date().getFullYear() + '-' + g.md;
var seen = false;
try { seen = !!localStorage.getItem(key); } catch (_) { }
if (seen && !preview) return;
var home = $('#screen-home');
if (!home || home.hidden || $$('.irv').some(function (x) { return !x.hidden; })) { if (auto) setTimeout(function () { check(true); }, 1500); return; }
try { localStorage.setItem(key, '1'); } catch (_) { }
openGreeting(g);
});
}
document.addEventListener('click', function (e) {
var t = e.target;
if (!t || !t.closest) return;
if (t.closest('.me-bday')) openPicker();
else if (t.closest('#iris-bday-banner') && todayG) openGreeting(todayG);
});
var obs = new MutationObserver(function () {
var box = $('#iris-me');
if (box && !$('.me-bday', box) && $('.me-tiles', box)) paint();
var home = $('#screen-home');
if (todayG && home && $('.home-intro', home) && !$('#iris-bday-banner', home)) paint();
});
function boot() {
obs.observe(document.body, { childList: true, subtree: true });
setTimeout(function () { paint(); check(true); }, 2500);
window.addEventListener('hashchange', function () { setTimeout(paint, 80); });
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
window.irisBirthday = { open: openPicker, show: function () { todays().then(function (g) { if (g) openGreeting(g); }); } };
})();
;(function () {
'use strict';
const core = window.__irisCore, home = document.getElementById('screen-home'), gate = document.querySelector('.access-gate');
if (!core || !home || !gate || document.getElementById('iris-firwick-style')) return;
const release = Date.parse('2027-01-01T00:00:00+03:00'), endpoint = 'api/firwick-2027.php';
const enc = new TextEncoder();
const style = document.createElement('style');
style.id = 'iris-firwick-style';
style.textContent = [
'#screen-home .fw27-mail{position:relative;display:grid;grid-template-columns:68px minmax(0,1fr) auto;gap:20px;align-items:center;margin:16px 0 24px;padding:22px 26px;background:radial-gradient(ellipse at 12% 130%,#77455a,transparent 58%),#40162d;color:#fff8ee;border-radius:22px;isolation:isolate;text-align:left;overflow:hidden;font-family:inherit}',
'#screen-home .fw27-mail::before{content:"";position:absolute;inset:0;pointer-events:none;z-index:-1;background:radial-gradient(#fff4d977 1px,transparent 1.4px) 0 0/47px 59px,radial-gradient(#fff4d942 1px,transparent 1.5px) 20px 10px/61px 71px;mask-image:linear-gradient(100deg,#000,transparent 32%,#000)}',
'#screen-home .fw27-mail svg{width:100%;height:auto;transform:rotate(-9deg);color:#fcf8f2;display:block}',
'#screen-home .fw27-mail strong{display:block;color:#fff8ee;font:normal clamp(23px,2.1vw,30px)/1.14 Georgia,serif;letter-spacing:-.03em;overflow-wrap:anywhere}',
'#screen-home .fw27-mail small{display:block;color:#f1ccdc;font:600 12px/1.35 system-ui,sans-serif;letter-spacing:.11em;text-transform:uppercase;margin-bottom:6px}',
'#screen-home .fw27-mail button,#fw27-modal button{border:0;min-height:44px;background:#fcf8f2;color:#561935;font:600 16px/1.25 system-ui,sans-serif;padding:13px 20px;border-radius:40px;cursor:pointer;touch-action:manipulation;box-shadow:none}',
'#screen-home .fw27-mail button:is(:hover,:focus-visible){background:#f6d8e6}#screen-home .fw27-mail button:focus-visible,#fw27-modal button:focus-visible{outline:2px solid #f1ccdc;outline-offset:3px}',
'#screen-home .fw27-mail [role=status]:not(:empty){display:block;font:normal 15px/1.4 system-ui,sans-serif;margin-top:8px;color:#fff8ee}',
'body #fw27-modal{box-sizing:border-box;position:fixed;inset:0;width:100%;height:100vh;height:100dvh;max-height:none;max-width:none;padding:0;margin:0;border:0;border-radius:0;background:#252439;color:#fff8ee;overflow:hidden;overscroll-behavior:contain;z-index:2147483645}',
'body #fw27-modal[open]{display:flex;flex-direction:column}#fw27-modal::backdrop{background:#252439}body:has(#fw27-modal[open]){overflow:hidden}',
'#fw27-modal .fw27-head{flex:0 0 auto;display:flex;align-items:center;justify-content:space-between;padding:max(3px,env(safe-area-inset-top)) max(16px,env(safe-area-inset-right)) 3px max(16px,env(safe-area-inset-left));border-bottom:1px solid #ffffff30;color:#f2dce7;font:italic 17px/1.1 Georgia,serif}',
'#fw27-modal button{color:#fff8ee;background:transparent;padding:4px 8px;font-size:15px}#fw27-modal iframe{box-sizing:border-box;flex:1 1 0;min-height:0;width:100%;border:0;display:block;background:#fcf8f2}',
'@media(max-width:680px){#screen-home .fw27-mail{grid-template-columns:46px minmax(0,1fr);padding:20px;gap:16px 13px}#screen-home .fw27-mail button{grid-column:1/-1;width:100%;padding:12px}#screen-home .fw27-mail small{font-size:11px}}'
].join('\n');
document.head.appendChild(style);
const decode = s => Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/').padEnd(Math.ceil(s.length/4)*4,'=')), c=>c.charCodeAt(0));
function encode(d) {return btoa(String.fromCharCode(...new Uint8Array(d))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');}
function hash(v) {return crypto.subtle.digest('SHA-256', enc.encode(v));}
const aes = bytes => crypto.subtle.importKey('raw',bytes,'AES-GCM',false,['decrypt']);
const read = (key,iv,data,tag) => crypto.subtle.decrypt({name:'AES-GCM',iv,additionalData:enc.encode('iris:firwick:2027:'+tag)},key,data);
let available=false, clockBusy=false, clockTimer, queued=false, busy=false, active=null, card, button, status, owner, cache=null;
function session() {
const st=core.state();
if(!st || st.role!=='student' || !st.profile || st.profile==='teacher' || !gate.hidden || document.body.classList.contains('teacher-access') || !document.body.classList.contains('locked'))return null;
const name=(document.getElementById('access-name')?.textContent||'').trim();
if(!name)return null;
let t=new URLSearchParams(location.search).get('k');
if(!t)try{t=(JSON.parse(localStorage.getItem('iris-access-v1')||'null')||{}).t;}catch(_){}
if(!t)return null;
return {t,profile:st.profile,name};
}
function same(a,b) {return !!(a&&b&&a.t===b.t&&a.profile===b.profile&&a.name===b.name);}
async function request(method) {
const c=new AbortController(), timer=setTimeout(()=>c.abort(),15000);
try{
const r=await fetch(endpoint,{method,signal:c.signal,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',redirect:'error'});
if(!r.ok)throw Error('offline');
const seconds=r.headers.get('X-Iris-Until'), stamp=Date.parse(r.headers.get('Date'));
const wait=seconds!==null?Number(seconds)*1000:release-(Number.isFinite(stamp)?stamp:Date.now());
if(!Number.isFinite(wait))throw Error('clock');
if(method==='HEAD'||wait>0||r.status===204)return {wait:r.status===204?Math.max(wait,1200):wait};
const body=await r.text();
return {payload:JSON.parse(body.startsWith('<?php')?body.slice(body.indexOf('?>')+2):body)};
}finally{clearTimeout(timer);}
}
function later(ms){clearTimeout(clockTimer);clockTimer=setTimeout(checkClock,Math.min(2147000000,Math.max(ms,500)));}
async function checkClock(){
if(available||clockBusy||!session()||document.hidden)return;
clockBusy=true;
try{
const x=await request('HEAD');
if(x.wait<=0){available=true;clearTimeout(clockTimer);update();}
else later(x.wait+150);
}catch(_){later(60000);}
finally{clockBusy=false;}
}
function currentStats(){
const rows=[];
for(const box of home.querySelectorAll('.stat-row .stat-box')){
const n=box.querySelector('strong')?.textContent.trim(), label=box.querySelector('span')?.textContent.trim();
const names={'этапов завершено':'Пройдено этапов','верных ответов':'Верных ответов','слов в словаре':'Слов в словаре'};
if(names[label]&&/^\d{1,6}$/.test(n)&&Number(n)>0)rows.push([n,names[label]]);
}
return rows.slice(0,3);
}
async function unwrap(user) {
const id=encode(await hash('iris-kid:'+user.t)).slice(0,16);
if(cache&&cache.id===id)return cache;
const x=await request('GET');
if(!x.payload){available=false;later(x.wait+200);update();throw Error('early');}
const box=x.payload;
if(box.v!==1||!box.boxes[id])throw Error('recipient');
const item=decode(box.boxes[id]);
const k=await aes(await hash('iris-content:'+user.t));
const ck=await read(k,item.slice(0,12),item.slice(12),'recipient');
const plain=await read(await aes(ck),decode(box.iv),decode(box.game),'game');
return {id,html:new TextDecoder().decode(plain)};
}
function close(){
if(!active)return;
const old=active;active=null;
window.removeEventListener('message',old.loaded);
clearTimeout(old.timer);old.pipe?.close();
if(old.modal.open)old.modal.close();
old.modal.remove();button?.focus({preventScroll:true});
}
function finish(){busy=false;if(button){button.disabled=false;button.textContent='Открыть подарок';}}
function launch(payload,user) {
const modal=document.createElement('dialog');
modal.id='fw27-modal';modal.setAttribute('aria-label','Подарок от Иры');
modal.innerHTML='<div class="fw27-head"><span>The Last Letter</span><button type="button">В кабинет</button></div>';
const frame=document.createElement('iframe');
frame.title='Новогоднее письмо и игра на английском';
frame.setAttribute('sandbox','allow-scripts allow-downloads');
frame.setAttribute('referrerpolicy','no-referrer');
const prefix='iris-firwick27:'+payload.id+':';
const saved={};
const allowed=new Set(['play:guest','recap:guest']);
for(const key of allowed)try{const val=JSON.parse(localStorage.getItem(prefix+key)||'null');if(val&&typeof val==='object')saved[key]=val;}catch(_){}
const name=user.name.replace(/\s*\(.*\)$/,'').replace(/\s+[А-ЯЁA-Z]\.$/,'').trim().slice(0,45);
function loaded(e){
if(e.source!==frame.contentWindow||e.data!=='firwick-ready'||active?.modal!==modal||!same(user,session()))return;
window.removeEventListener('message',loaded);
const link=new MessageChannel();
active.pipe=link.port1;
link.port1.onmessage=event=>{
if(active?.modal!==modal||!same(user,session()))return;
const d=event.data||{};
if(d.ready){clearTimeout(active.timer);return;}
if(d.close){close();return;}
if(!allowed.has(d.key)||!d.val||typeof d.val!=='object')return;
try{const v=JSON.stringify(d.val);if(v.length<24000)localStorage.setItem(prefix+d.key,v);}catch(_){}
};
frame.contentWindow.postMessage({type:'firwick-start',name,summary:currentStats(),saved},'*',[link.port2]);
}
active={modal,loaded,user};
active.timer=setTimeout(()=>{if(active?.modal===modal){close();status.textContent='Браузер не открыл подарок. Попробуй ещё раз в Safari или Chrome.';}},12000);
window.addEventListener('message',loaded);
modal.querySelector('button').onclick=close;
modal.onclose=()=>{if(active?.modal===modal)close();};
frame.srcdoc=payload.html;modal.append(frame);document.body.append(modal);modal.showModal();
}
async function open(){
const user=session();
if(!available||!same(user,owner)||busy||active||home.hidden)return;
button.disabled=true;busy=true;button.textContent='Открываем…';status.textContent='';
try{
const payload=await unwrap(user);
if(!same(session(),user)||home.hidden||!card.isConnected)return;
cache=payload;launch(payload,user);
}catch(err){
close();
if(status&&same(session(),user))status.textContent=err.message==='recipient'?'Открой кабинет по своей личной ссылке.':'Не удалось открыть подарок. Проверь интернет и попробуй ещё раз.';
}finally{finish();}
}
function update(){
const current=session();
if(!current||!same(current,owner)||home.hidden||!available){
close();card?.remove();card=null;button=null;status=null;
if(!current||!same(current,owner)){owner=current;cache=null;}
if(!current){clearTimeout(clockTimer);clockTimer=null;}
if(!available&&current&&!clockTimer)checkClock();else if(available&&current&&!home.hidden)tick();
return;
}
if(card?.isConnected)return;
const intro=home.querySelector('.home-intro');
if(!intro)return;
card=document.createElement('section');card.className='fw27-mail';card.setAttribute('aria-label','Новогодний подарок');
card.innerHTML='<svg aria-hidden="true" viewBox="0 0 78 66"><g fill="#f3cddd"><path d="M37 0l1 5 5 1-5 1-1 5-1-5-5-1 5-1zM68 5l1 4 4 1-4 1-1 4-1-4-4-1 4-1z"/></g><rect x="3" y="16" width="70" height="46" rx="3" fill="#fcf8f2"/><path d="M4 61L35 35h6l31 26M4 17l34 25 34-25" stroke="#b37a80" fill="none"/><circle cx="38" cy="40" r="10" fill="#772b49"/><path d="M34 47c5-3 3-4 1-6-4-5 1-9 5-7 6 3 2 11-6 13" fill="#fcf8f2"/></svg><div><small>1 января · 2027</small><strong>Тебе письмо от Иры</strong><span role="status"></span></div><button type="button" aria-haspopup="dialog">Открыть подарок</button>';
status=card.querySelector('[role=status]');button=card.querySelector('button');button.onclick=open;
intro.after(card);
}
function tick(){if(queued)return;queued=true;queueMicrotask(()=>{queued=false;update();});}
const obs=new MutationObserver(tick);
obs.observe(home,{childList:true,attributes:true,attributeFilter:['hidden']});
obs.observe(gate,{attributes:true,attributeFilter:['hidden']});
obs.observe(document.body,{attributes:true,attributeFilter:['class']});
const tag=document.getElementById('access-name');
if(tag)obs.observe(tag,{childList:true,characterData:true,subtree:true});
window.addEventListener('storage',e=>{if(!e.key||e.key==='iris-access-v1'){close();cache=null;tick();}});
window.addEventListener('pagehide',()=>{close();cache=null;});
function wake(){if(!document.hidden){update();if(!available)checkClock();}}
document.addEventListener('visibilitychange',wake);
window.addEventListener('pageshow',wake);window.addEventListener('online',wake);
update();
})();