/* 🎨 Новогодние наклейки в акварельном стиле (свои рисунки) и пушистая ёлка-наклейка для игр (nygames.js).
   window.irisSticker(имя) — svg 48×48 с белой каймой; window.irisTree(плотность) — ёлка в поле 200×250 (рисуется по одному и тому же
   «зерну», поэтому всегда одинаковая). Фильтры (акварельный край и белая кайма) — один раз на страницу, #iris-ny-defs. */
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
    // ---------- пушистая акварельная ёлка ----------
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
        // слои веток: [цвета от, до, длина от, до, толщина, прозрачность]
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
