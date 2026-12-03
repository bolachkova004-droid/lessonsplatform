/* 🎄 Адвент-календарь и новогоднее оформление.
   Данные — в <script id="iris-advent"> (tools/data/advent.py). Пока on = false, ничего не видно;
   предпросмотр: ?ny=2026-12-05 (любая дата) — запоминается до закрытия вкладки, ?ny=off — выключить. */
(function () {
    'use strict';
    var $ = function (s, r) { return (r || document).querySelector(s); };
    var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
    var A = null;
    try { A = JSON.parse(($('#iris-advent') || {}).textContent || 'null'); } catch (_) { }
    if (!A || !A.days) return;
    var C = window.__irisCore || null;
    // золотые рисунки на окошках (линии в стиле открыток; class="f" — заливка)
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
    // ---------- дата (с предпросмотром) ----------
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
    // ---------- кто смотрит и какой уровень ----------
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
    // ---------- прогресс: окошки и звёзды (у ученика — в профиле, синхронизируется) ----------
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
    // ---------- новогоднее оформление: искорки, лента с бантом ----------
    // рисунки берутся из экрана загрузки (#iris-boot есть в каждой странице): 0 домик, 1 бант, 2 пряник, 3 ёлка, 4 леденец, 5 подарок, 6 какао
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
        // искорки, как на экране загрузки: золотые и клюквенные звёздочки и сахарные крупинки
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
            // лента-леденец, бант посередине и (на широком экране) пряничные подвески на ниточках
            var h = '<div class="ny-rib"></div><div class="ny-bow">' + bootBow() + '</div>';
            HANG.forEach(function (x, j) { h += '<span class="ny-hang" style="--l:' + x[0] + ';--len:' + x[1] + 'px;--t:' + (3.2 + j * .35) + 's;--d:-' + (j * .7) + 's">' + bootIcon(x[2]) + '</span>'; });
            g.innerHTML = h;
            document.body.appendChild(g);
        }
        startSnow();
    }
    // ---------- баннер на главной ----------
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
    // плавающая кнопка — там, где нет баннера (у преподавателя, в уроке)
    function fab() {
        var b = $('#iris-adv-fab'), home = $('#screen-home'), show = advOn() && !(home && !home.hidden && $('#iris-adv-banner'));
        if (!show) { if (b) b.remove(); return; }
        if (!b) { b = document.createElement('button'); b.id = 'iris-adv-fab'; b.type = 'button'; b.setAttribute('data-adv-open', ''); b.setAttribute('aria-label', 'Адвент-календарь'); b.innerHTML = bootIcon(3) || '🎄'; document.body.appendChild(b); }
        var s = store(), n = openDay();
        b.classList.toggle('has-due', !!(n && !s.o[n]));
    }
    // ---------- календарь ----------
    // окошки вперемешку, как в настоящем календаре, и разного размера: big — 2×2, w — широкое, t — высокое
    var ORDER = [12, 3, 25, 7, 18, 1, 22, 9, 15, 28, 5, 20, 31, 11, 2, 26, 14, 8, 24, 17, 4, 29, 10, 21, 6, 13, 27, 19, 16, 23, 30];
    var SIZE = { 25: 'big', 31: 'big', 3: 'w', 8: 'w', 14: 'w', 20: 'w', 27: 'w', 12: 'w', 6: 't', 11: 't', 17: 't', 22: 't', 29: 't' }; // 31 + 6 + 6 + 5 = 48 клеток: ровно 12 рядов по 4 или 8 по 6
    // рисунки крышек: у «простых» — номер в углу и золотой рисунок, у узорных — номер в кружке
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
