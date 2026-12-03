/* 🎮 Новогодние игры «Winter Games» (вместе с новогодним оформлением, irisAdvent.ny()). Рисунки — наклейки из nystickers.js.
   «Нарядим ёлку» — значение → слово, игрушку ученик вешает сам; «Мешок Деда Мороза» — услышь слово → поймай подарок;
   «Гирлянда» — собери предложение; «Christmas Quiz» — выбор, правда/неправда, пропуск. В уроке (раздел Games) — со словами и
   предложениями урока; в адвент-календаре (кнопка «Новогодние игры») — с новогодними словами, викториной и детективом
   «Who took the star?» из tools/data/advent.py. Лучшие результаты ученика — в профиле (iris-nygames), наряженная ёлка — в браузере. */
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

    // ---------- результаты ----------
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

    // ---------- 1. Нарядим ёлку ----------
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

    // ---------- 2. Мешок Деда Мороза ----------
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

    // ---------- 3. Гирлянда ----------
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

    // ---------- 4. Christmas Quiz ----------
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

    // ---------- 5. Детектив «Who took the star?» (календарь) ----------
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

    // ---------- карточки ----------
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
    // в адвент-календаре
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
