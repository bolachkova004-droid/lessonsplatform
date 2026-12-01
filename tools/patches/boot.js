/* 🎄 Включить новогодний экран загрузки (ES5: работает и на старых планшетах). __IRIS_NY__ подставляет tools/apply.py */
(function () {
    try {
        var A = __IRIS_NY__, p = '', q = (location.search.match(/[?&]ny=([^&#]+)/) || [])[1];
        try { p = q === 'off' ? '' : q && /^\d{4}-\d{2}-\d{2}$/.test(q) ? q : sessionStorage.getItem('iris-ny') || ''; } catch (e) { }
        var d = new Date(), t = p || d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
        if ((A.on || p) && t >= A.from && t <= A.to) document.documentElement.className += ' iris-ny-boot';
    } catch (e) { }
})();
