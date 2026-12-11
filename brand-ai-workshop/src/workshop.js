/* brand-ai-workshop: jump with #N, keep the hash in sync, countdown timers (.ws-timer[data-sec]).
   Runs after the AI Training deck's own script, so go/cur/slides already exist. */
(function () {
    const fmt = s => String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0');
    const timers = new Map();

    function setup(el) {
        const full = +el.dataset.sec;
        const st = { left: full, run: false, id: null };
        const stop = () => { st.run = false; clearInterval(st.id); };
        const tick = () => {
            st.left = Math.max(0, st.left - 1);
            el.textContent = fmt(st.left);
            if (!st.left) { stop(); el.classList.add('done'); }
        };
        st.start = () => {
            if (st.run || !st.left) return;
            st.run = true;
            el.classList.remove('paused');
            st.id = setInterval(tick, 1000);
        };
        st.reset = () => { stop(); st.left = full; el.textContent = fmt(full); el.classList.remove('done', 'paused'); };
        el.addEventListener('click', e => {
            e.stopPropagation();
            if (st.run) { stop(); el.classList.add('paused'); } else st.start();
        });
        el.addEventListener('dblclick', e => { e.stopPropagation(); st.reset(); st.start(); });
        el.textContent = fmt(full);
        timers.set(el, st);
    }
    document.querySelectorAll('.ws-timer[data-sec]').forEach(setup);

    const baseGo = go;
    window.go = function (n) {
        baseGo(n);
        history.replaceState(null, '', '#' + (cur + 1));
        // a timer starts by itself the first time its slide is shown
        timers.forEach((st, el) => {
            if (slides[cur].contains(el) && !st.run && st.left === +el.dataset.sec) st.start();
        });
    };

    const m = location.hash.match(/^#(\d+)$/);
    if (m) go(+m[1] - 1);
})();
