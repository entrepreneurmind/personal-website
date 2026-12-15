// Motion und Interaktion der Angebotsseite.
// Grundsatz wie bisher: Der Ruhe-Zustand im Markup ist die fertige Ansicht. Ohne dieses
// Skript, ohne JavaScript und bei prefers-reduced-motion ist die Seite vollstaendig
// lesbar. Jede Bewegung laeuft nur, solange ihr Element sichtbar und der Tab aktiv ist.
(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const fine = matchMedia('(hover: hover) and (pointer: fine)');

  // ---------- Sektionen treten beim Hereinscrollen ein, einmal, dann bleiben sie ----------
  // Verstecken darf erst gelten, wenn dieses Skript wirklich laeuft: die Klasse
  // .reveal-ready wird hier gesetzt, nicht im Head. Faellt site.js aus, bleibt alles sichtbar.
  // Bewusst kein IntersectionObserver: die Messung per Rechteck im ohnehin vorhandenen
  // Scroll-Handler ist deterministisch und hat im Test zuverlaessig ausgeloest.
  let pending = [...document.querySelectorAll('.reveal')];
  const revealAll = () => {
    pending.forEach((el) => el.classList.add('in'));
    pending = [];
  };
  if (pending.length) {
    if (reduced.matches) {
      revealAll();
    } else {
      document.documentElement.classList.add('reveal-ready');
    }
  }
  function checkReveals() {
    if (!pending.length) return;
    const limit = innerHeight * 0.92;
    pending = pending.filter((el) => {
      const r = el.getBoundingClientRect();
      if (r.top < limit && r.bottom > 0) { el.classList.add('in'); return false; }
      return true;
    });
  }

  // ---------- Ambient: das Band laeuft nur, solange es sichtbar ist ----------
  const ambient = [...document.querySelectorAll('[data-ambient]')];
  if (ambient.length) {
    const ao = new IntersectionObserver((entries) => {
      for (const entry of entries) entry.target.dataset.running = String(entry.isIntersecting && !document.hidden);
    });
    ambient.forEach((el) => ao.observe(el));
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) ambient.forEach((el) => { el.dataset.running = 'false'; });
    });
  }

  // ---------- Navigation: Schatten ab dem ersten Scroll, aktiver Abschnitt markiert ----------
  let ticking = false;
  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      document.body.dataset.scrolled = String(scrollY > 12);
      checkReveals();
    });
  };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll, { passive: true });
  addEventListener('load', onScroll);
  addEventListener('hashchange', onScroll);
  onScroll();
  // Nach dem Laden der Schriften verschieben sich Hoehen. Einmal nachmessen.
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(onScroll).catch(() => {});

  const navLinks = [...document.querySelectorAll('.nav-links a[href^="#"]')];
  const targets = navLinks
    .map((a) => ({ a, el: document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))) }))
    .filter((t) => t.el);
  if (targets.length) {
    // Die Markierung haengt am Satz der gerade sichtbaren Abschnitte, nicht am letzten
    // Ereignis. Sonst bleibt oben auf der Seite der zuletzt besuchte Punkt aktiv,
    // obwohl gar kein Abschnitt mehr im Band liegt.
    const visible = new Set();
    const spy = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) visible.add(entry.target);
        else visible.delete(entry.target);
      }
      const current = targets.find((t) => visible.has(t.el));
      navLinks.forEach((a) => {
        if (current && a === current.a) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    targets.forEach((t) => spy.observe(t.el));
  }

  // ---------- Podcast: der Spotify-Player kommt erst auf Klick ----------
  // Bis dahin laedt die Seite nichts von Spotify. Ohne dieses Skript bleibt die
  // Flaeche ein gewoehnlicher Link auf die Show, die neueste Folge inklusive.
  document.querySelectorAll('a[data-embed]').forEach((link) => {
    link.addEventListener('click', (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      const frame = document.createElement('iframe');
      frame.className = 'pod-embed';
      frame.src = link.dataset.embed;
      frame.title = link.dataset.embedTitle || 'Podcast-Player';
      frame.height = '352';
      frame.allow = 'autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
      frame.loading = 'lazy';
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      link.replaceWith(frame);
    });
  });

  // ---------- Cursor: weiches Licht auf Karten, Halo im CTA-Band mit leichtem Nachlauf ----------
  if (fine.matches && !reduced.matches) {
    document.querySelectorAll('.scope article, .price').forEach((card) => {
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        card.style.setProperty('--mx', `${e.clientX - r.left}px`);
        card.style.setProperty('--my', `${e.clientY - r.top}px`);
      });
    });

    document.querySelectorAll('.band').forEach((band) => {
      const halo = band.querySelector('.band-halo');
      if (!halo) return;
      let tx = 0, ty = 0, x = 0, y = 0, raf, inside = false;
      const loop = () => {
        raf = undefined;
        x += (tx - x) * 0.12;
        y += (ty - y) * 0.12;
        halo.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
        if (inside && (Math.abs(tx - x) > 0.5 || Math.abs(ty - y) > 0.5)) raf = requestAnimationFrame(loop);
      };
      band.addEventListener('pointerenter', (e) => {
        const r = band.getBoundingClientRect();
        inside = true;
        x = tx = e.clientX - r.left;
        y = ty = e.clientY - r.top;
        halo.style.transform = `translate(${x}px,${y}px)`;
      });
      band.addEventListener('pointermove', (e) => {
        const r = band.getBoundingClientRect();
        tx = e.clientX - r.left;
        ty = e.clientY - r.top;
        if (raf === undefined) raf = requestAnimationFrame(loop);
      });
      band.addEventListener('pointerleave', () => {
        inside = false;
        if (raf !== undefined) { cancelAnimationFrame(raf); raf = undefined; }
      });
    });
  }
})();

// ---------- Blog: Rubrikfilter auf der Uebersicht (specs/blog.md) ----------
// Ohne JavaScript bleiben alle Karten sichtbar und die Knoepfe ausgeblendet (CSS).
// Die Wahl steht in der Adresse (#rubrik-<id>), damit ein geteilter Link gefiltert oeffnet.
(() => {
  const chips = [...document.querySelectorAll('.filter-chip')];
  const cards = [...document.querySelectorAll('.post-grid .post-card')];
  if (!chips.length || !cards.length) return;
  const apply = (id, push) => {
    if (!chips.some((c) => c.dataset.filter === id)) id = 'all';
    chips.forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.filter === id)));
    cards.forEach((card) => { card.hidden = id !== 'all' && card.dataset.rubric !== id; });
    if (push) history.replaceState(null, '', id === 'all' ? location.pathname : `#rubrik-${id}`);
  };
  chips.forEach((c) => c.addEventListener('click', () => apply(c.dataset.filter, true)));
  const fromHash = () => apply((location.hash.match(/^#rubrik-([\w-]+)$/) || [])[1] || 'all', false);
  addEventListener('hashchange', fromHash);
  fromHash();
})();
