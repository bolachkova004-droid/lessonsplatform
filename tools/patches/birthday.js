/* 🎂 День рождения: ученик указывает дату в кабинете (плитка «День рождения» в «Моей цели»), в этот день
   платформа поздравляет его (конфетти, открытка на английском с переводом и озвучкой).
   Личные поздравления преподавателя — в <script id="iris-greet"> (tools/data/greetings.json): каждое зашифровано
   ключом своего ученика, как уроки, поэтому ни дата, ни текст не видны никому другому.
   Предпросмотр: ?bday=12-11 — считать сегодняшней датой 11 декабря (до закрытия вкладки), ?bday=off — выключить. */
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
    // ---------- дата ----------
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
    // дата хранится в «fields» — синхронизируется между устройствами ученика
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
    // ---------- личное поздравление (расшифровка ключом ученика) ----------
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
    // что показать сегодня: личное поздравление с сегодняшней датой, иначе — общее, если сегодня день рождения ученика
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
    // ---------- окна ----------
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
    // ---------- конфетти ----------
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
    // ---------- плитка в «Моей цели» и баннер в день рождения ----------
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
