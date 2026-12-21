/* THE GRAND JOURNEY · 2027 — Interactive Editorial Engine */
(() => {
  const esc = (s) =>
    String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // Encode each path segment so spaces, #, accents, arrows, and apostrophes work reliably in browsers
  const assetUrl = (p) =>
    p ? p.split('/').map((seg) => encodeURIComponent(seg)).join('/') : '';

  const money = (n) =>
    '$' + Number(n || 0).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });

  const statusBadge = (s) => {
    const map = {
      verified: ['status-verified', 'Owner-Verified'],
      estimated: ['status-estimated', 'Estimated'],
      planned: ['status-planned', 'Planned'],
      unverified: ['status-unverified', 'Unverified'],
      reference: ['status-reference', 'Reference'],
    };
    const [cls, lbl] = map[s] || ['status-reference', s || 'Info'];
    return `<span class="badge ${cls}">${esc(lbl)}</span>`;
  };

  let DATA = null;
  let WORLD_MAP = null;
  let lbItems = [];
  let lbIndex = 0;

  // Lightbox Controller
  const lb = document.getElementById('lightbox');
  const lbImg = document.getElementById('lb-img');
  const lbMeta = document.getElementById('lb-meta');
  const lbCap = document.getElementById('lb-caption');
  const lbCounter = document.getElementById('lb-counter');
  const lbOpen = document.getElementById('lb-open');

  function openLightbox(items, index = 0) {
    if (!items || !items.length) return;
    lbItems = items;
    lbIndex = Math.max(0, Math.min(index, items.length - 1));
    renderLightbox();
    lb.hidden = false;
    document.body.style.overflow = 'hidden';
  }
  function closeLightbox() {
    lb.hidden = true;
    lbImg.src = '';
    document.body.style.overflow = '';
  }
  function stepLightbox(delta) {
    if (!lbItems.length) return;
    lbIndex = (lbIndex + delta + lbItems.length) % lbItems.length;
    renderLightbox();
  }
  function renderLightbox() {
    const it = lbItems[lbIndex];
    const url = assetUrl(it.path);
    lbImg.src = url;
    lbImg.alt = it.caption || it.filename || 'Evidence screenshot';
    lbMeta.textContent = `${it.tag || `${it.city} · ${it.category}`}  ·  ${it.filename || ''}`;
    lbCap.textContent = it.caption || '';
    lbCounter.textContent = `${lbIndex + 1} / ${lbItems.length}`;
    lbOpen.href = url;
  }

  document.getElementById('lb-close').addEventListener('click', closeLightbox);
  document.getElementById('lightbox-backdrop').addEventListener('click', closeLightbox);
  document.getElementById('lb-prev').addEventListener('click', () => stepLightbox(-1));
  document.getElementById('lb-next').addEventListener('click', () => stepLightbox(1));
  document.addEventListener('keydown', (e) => {
    if (lb.hidden) return;
    if (e.key === 'Escape') closeLightbox();
    if (e.key === 'ArrowLeft') stepLightbox(-1);
    if (e.key === 'ArrowRight') stepLightbox(1);
  });

  // Helper to lookup evidence object by path
  function findEvidence(path) {
    return DATA.evidence.find((e) => e.path === path) || {
      path, filename: path.split('/').pop(), city: 'Evidence', category: 'Screenshot', tag: 'Evidence', caption: path.split('/').pop()
    };
  }

  // Mobile nav & sticky header
  const header = document.getElementById('site-header');
  const navToggle = document.getElementById('nav-toggle');
  const siteNav = document.getElementById('site-nav');
  navToggle.addEventListener('click', () => {
    const open = siteNav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', String(open));
  });
  siteNav.querySelectorAll('a').forEach((a) =>
    a.addEventListener('click', () => {
      siteNav.classList.remove('open');
      navToggle.setAttribute('aria-expanded', 'false');
    })
  );
  window.addEventListener('scroll', () => {
    header.classList.toggle('scrolled', window.scrollY > 40);
  });

  // Intersection Observer for reveals & active nav
  function setupObservers() {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting) {
            en.target.classList.add('visible');
            io.unobserve(en.target);
          }
        });
      },
      { threshold: 0.08 }
    );
    document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

    const navLinks = Array.from(siteNav.querySelectorAll('a[href^="#"]'));
    const secIO = new IntersectionObserver(
      (entries) => {
        entries.forEach((en) => {
          if (!en.isIntersecting) return;
          const id = '#' + en.target.id;
          navLinks.forEach((l) => l.classList.toggle('active', l.getAttribute('href') === id));
        });
      },
      { rootMargin: '-40% 0px -55% 0px' }
    );
    document.querySelectorAll('main section[id]').forEach((s) => secIO.observe(s));
  }

  // 1. Render Geographically Accurate Interactive World Route SVG (Natural Earth)
  function renderRouteMap() {
    const stops = DATA.routeStops;
    const wrap = document.getElementById('route-map-wrap');
    const toggleBtns = document.querySelectorAll('.map-toggle-btn');
    let currentView = 'world';

    const worldLabelOffsets = {
      JFK: [-10, 20, 'middle'],
      PAR: [-12, -12, 'end'],
      MIL: [-12, 6, 'end'],
      ROM: [-8, 19, 'middle'],
      LUZ: [0, -14, 'middle'],
      KRK: [12, -10, 'start'],
      ATH: [13, 13, 'start'],
      KTM: [14, 4, 'start'],
    };
    const europeLabelOffsets = {
      PAR: [-14, -10, 'end'],
      MIL: [-14, 8, 'end'],
      ROM: [14, 6, 'start'],
      LUZ: [0, -15, 'middle'],
      KRK: [14, -6, 'start'],
      ATH: [14, 8, 'start'],
    };

    function draw(view) {
      currentView = view;
      const isEu = view === 'europe';
      const landD = isEu ? WORLD_MAP.europePath : WORLD_MAP.worldPath;
      const gratD = isEu ? WORLD_MAP.europeGraticule : WORLD_MAP.worldGraticule;
      const arcsData = isEu ? WORLD_MAP.europeArcs : WORLD_MAP.worldArcs;
      const visibleStops = isEu ? stops.filter((s) => !['JFK', 'KTM'].includes(s.code)) : stops;

      const arcs = arcsData.map((a) =>
        `<path class="map-arc ${a.from === 'KTM' ? 'return' : ''}" d="${a.d}"></path>`
      ).join('');

      const pins = visibleStops.map((s, idx) => {
        const c = WORLD_MAP.coords[s.code];
        const px = isEu ? c.ex : c.wx;
        const py = isEu ? c.ey : c.wy;
        const offsets = isEu ? europeLabelOffsets : worldLabelOffsets;
        const [dx, dy, anchor] = offsets[s.code] || [0, -12, 'middle'];
        const target = s.cityKey ? `#dest-${s.cityKey}` : '#transport';
        const showSub = isEu || s.code === 'JFK' || s.code === 'KTM';
        // In world view, show full labels for non-overlapping hubs & key corners, and concise codes/full names cleanly
        const showLabel = isEu || ['JFK', 'PAR', 'ROM', 'KRK', 'ATH', 'KTM'].includes(s.code);
        return `
          <g class="map-pin" data-target="${target}" data-code="${esc(s.code)}" data-name="${esc(s.name)}" data-country="${esc(s.country)}" data-dates="${esc(s.dates)}" data-lat="${c.lat.toFixed(2)}" data-lon="${c.lon.toFixed(2)}" data-px="${px}" data-py="${py}" tabindex="0" role="button" aria-label="${esc(s.name)} — ${esc(s.dates)}">
            <circle class="halo" cx="${px}" cy="${py}" r="${s.role === 'hub' ? 11 : 9}"></circle>
            <circle class="dot" cx="${px}" cy="${py}" r="${s.role === 'hub' ? 4.8 : 4}"></circle>
            ${showLabel ? `<text class="label" x="${px + dx}" y="${py + dy}" text-anchor="${anchor}">${esc(s.name.toUpperCase())}</text>` : ''}
            ${showSub ? `<text class="sub" x="${px + dx}" y="${py + dy + 11}" text-anchor="${anchor}">${esc(s.dates)}</text>` : ''}
          </g>
        `;
      }).join('');

      wrap.innerHTML = `
        <svg viewBox="0 0 1000 480" aria-label="Geographically accurate Natural Earth world journey route map">
          <path class="map-graticule" d="${gratD}"></path>
          <path class="map-land" d="${landD}"></path>
          ${arcs}
          ${pins}
        </svg>
        <div class="map-tooltip" id="map-tooltip" hidden></div>
      `;

      const tip = document.getElementById('map-tooltip');
      wrap.querySelectorAll('.map-pin').forEach((g) => {
        const go = () => {
          const el = document.querySelector(g.dataset.target);
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
        };
        const showTip = () => {
          const latStr = `${Math.abs(Number(g.dataset.lat))}°${Number(g.dataset.lat) >= 0 ? 'N' : 'S'}`;
          const lonStr = `${Math.abs(Number(g.dataset.lon))}°${Number(g.dataset.lon) >= 0 ? 'E' : 'W'}`;
          tip.innerHTML = `<strong>${esc(g.dataset.name)}, ${esc(g.dataset.country)}</strong><span>${esc(g.dataset.dates)} · ${latStr}, ${lonStr}</span>`;
          tip.style.left = `${(Number(g.dataset.px) / 1000) * 100}%`;
          tip.style.top = `${(Number(g.dataset.py) / 480) * 100}%`;
          tip.hidden = false;
        };
        const hideTip = () => { tip.hidden = true; };
        g.addEventListener('click', go);
        g.addEventListener('mouseenter', showTip);
        g.addEventListener('mouseleave', hideTip);
        g.addEventListener('focus', showTip);
        g.addEventListener('blur', hideTip);
        g.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go(); } });
      });
    }

    toggleBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        toggleBtns.forEach((b) => b.classList.toggle('active', b === btn));
        draw(btn.dataset.mapView);
      });
    });

    draw(currentView);
  }

  // 2. Chronological Itinerary
  function renderItinerary() {
    const filterWrap = document.getElementById('itinerary-filters');
    const timeline = document.getElementById('itinerary-timeline');
    const countEl = document.getElementById('itinerary-count');
    const opts = [
      ['', 'All 20 Days'],
      ...DATA.destinations.map((d) => [d.key, d.name]),
      ['transit', 'Long-Haul Transit'],
    ];
    let activeKey = '';

    filterWrap.innerHTML = opts.map(([k, lbl]) =>
      `<button class="pill ${k === '' ? 'active' : ''}" data-key="${k}">${esc(lbl)}</button>`
    ).join('');

    function draw() {
      const days = DATA.itinerary.filter((d) => !activeKey || d.cityKey === activeKey);
      countEl.textContent = `Showing ${days.length} of ${DATA.itinerary.length} calendar days`;
      timeline.innerHTML = days.map((d, idx) => `
        <article class="day-card ${idx < 2 || activeKey ? 'open' : ''}">
          <button class="day-head" type="button">
            <span class="day-num">${esc(d.day)}</span>
            <span class="day-date">${esc(d.date)}</span>
            <div class="day-title-wrap">
              <span>${esc(d.city)}</span>
              <strong>${esc(d.title)}</strong>
            </div>
            <span class="day-chevron">&#9662;</span>
          </button>
          <div class="day-body">
            ${d.items.map((it) => `
              <div class="day-item">
                <span class="t-time">${esc(it.time)}</span>
                <span class="type-tag type-${esc(it.type)}">${esc(it.type)}</span>
                <span>${esc(it.text)}</span>
              </div>
            `).join('')}
          </div>
        </article>
      `).join('');
      timeline.querySelectorAll('.day-head').forEach((btn) =>
        btn.addEventListener('click', () => btn.closest('.day-card').classList.toggle('open'))
      );
    }

    filterWrap.addEventListener('click', (e) => {
      const b = e.target.closest('.pill');
      if (!b) return;
      activeKey = b.dataset.key;
      filterWrap.querySelectorAll('.pill').forEach((p) => p.classList.toggle('active', p === b));
      draw();
    });
    document.getElementById('expand-all-days').addEventListener('click', () =>
      timeline.querySelectorAll('.day-card').forEach((c) => c.classList.add('open'))
    );
    document.getElementById('collapse-all-days').addEventListener('click', () =>
      timeline.querySelectorAll('.day-card').forEach((c) => c.classList.remove('open'))
    );
    draw();
  }

  // 3. Seven Destination Chapters
  function renderDestinations() {
    const wrap = document.getElementById('destination-chapters');
    wrap.innerHTML = DATA.destinations.map((d, i) => {
      const hotel = DATA.hotels.find((h) => h.cityKey === d.key);
      const acts = DATA.activities.filter((a) => a.cityKey === d.key);
      const meals = DATA.restaurants.filter((r) => r.cityKey === d.key);
      const evs = DATA.evidence.filter((e) => e.cityKey === d.key);

      return `
        <article class="dest-chapter ${i % 2 === 1 ? 'alt' : ''}" id="dest-${d.key}">
          <div class="dest-grid">
            <div class="dest-photo-col reveal">
              <div class="dest-photo-wrap">
                <img src="${assetUrl(d.cover)}" alt="${esc(d.name)}, ${esc(d.country)}" loading="lazy" />
                <span class="dest-badge-num">${esc(d.index)}</span>
                <div class="dest-photo-caption">${esc(d.heroNote)}</div>
              </div>
            </div>
            <div class="dest-copy-col reveal">
              <p class="eyebrow dark">${esc(d.eyebrow)}</p>
              <h2>${esc(d.name)}</h2>
              <div class="dest-meta-row">
                <span>${esc(d.dates)}</span>
                <span>·</span>
                <span>${d.nights} Hotel Nights</span>
                <span>·</span>
                <span>${evs.length} Proofs</span>
              </div>
              <p class="dest-summary">${esc(d.summary)}</p>

              <div class="dest-tabs" role="tablist">
                <button class="dest-tab active" data-tab="highlights-${d.key}">Highlights</button>
                <button class="dest-tab" data-tab="stay-${d.key}">Stay</button>
                <button class="dest-tab" data-tab="dining-${d.key}">Dining (${meals.length})</button>
                <button class="dest-tab" data-tab="proofs-${d.key}">Evidence (${evs.length})</button>
              </div>

              <div class="dest-tab-panel" id="highlights-${d.key}">
                <ul class="dest-list">
                  ${acts.map((a) => `<li><div><strong>${esc(a.name)}</strong><br/><span class="muted">${esc(a.dateTime)}</span></div><strong>${esc(a.localPrice)}</strong></li>`).join('')}
                </ul>
              </div>

              <div class="dest-tab-panel" id="stay-${d.key}" hidden>
                ${hotel ? `
                  <ul class="dest-list">
                    <li><div><strong>${esc(hotel.name)}</strong><br/><span class="muted">${esc(hotel.address)}</span></div><strong>${esc(hotel.localPrice)}</strong></li>
                    <li><span class="muted">Room Type</span><span>${esc(hotel.room)}</span></li>
                    <li><span class="muted">Rate Plan &amp; Breakfast</span><span>${esc(hotel.ratePlan)} · Breakfast: ${esc(hotel.breakfast)}</span></li>
                    <li><span class="muted">Cancellation</span><span>${esc(hotel.cancel)}</span></li>
                  </ul>
                ` : ''}
              </div>

              <div class="dest-tab-panel" id="dining-${d.key}" hidden>
                <ul class="dest-list">
                  ${meals.map((m) => `<li><div><strong>${esc(m.date)} · ${esc(m.meal)}</strong> — ${esc(m.name)}<br/><span class="muted">${esc(m.cuisine)} · ${esc(m.certStatus || '')}</span></div><div class="dining-badges"><span class="badge halal-${esc(m.halalTier)}">${esc(m.halalLabel)}</span>${m.halalTier === 'halal_100' ? statusBadge('verified') : ''}</div></li>`).join('')}
                </ul>
              </div>

              <div class="dest-tab-panel" id="proofs-${d.key}" hidden>
                <div class="mini-gallery">
                  ${evs.slice(0, 8).map((ev, eidx) => `
                    <button class="mini-thumb" data-city="${d.key}" data-idx="${eidx}" title="${esc(ev.caption)}">
                      <img src="${assetUrl(ev.path)}" alt="${esc(ev.filename)}" loading="lazy" />
                    </button>
                  `).join('')}
                </div>
                <p style="margin:12px 0 0; font-size:0.76rem; color:var(--text-muted);">
                  Showing ${Math.min(8, evs.length)} of ${evs.length} archived screenshots for ${esc(d.name)}.
                  <a href="#evidence" data-jump-city="${d.key}" style="color:var(--gold-deep); font-weight:600;">Filter all in Evidence Gallery →</a>
                </p>
              </div>
            </div>
          </div>
        </article>
      `;
    }).join('');

    wrap.querySelectorAll('.dest-tabs').forEach((tabBar) => {
      tabBar.addEventListener('click', (e) => {
        const btn = e.target.closest('.dest-tab');
        if (!btn) return;
        const col = btn.closest('.dest-copy-col');
        tabBar.querySelectorAll('.dest-tab').forEach((b) => b.classList.toggle('active', b === btn));
        col.querySelectorAll('.dest-tab-panel').forEach((p) => (p.hidden = p.id !== btn.dataset.tab));
      });
    });

    wrap.querySelectorAll('.mini-thumb').forEach((btn) => {
      btn.addEventListener('click', () => {
        const evs = DATA.evidence.filter((e) => e.cityKey === btn.dataset.city);
        openLightbox(evs, Number(btn.dataset.idx));
      });
    });

    wrap.querySelectorAll('[data-jump-city]').forEach((a) => {
      a.addEventListener('click', () => {
        const sel = document.getElementById('evidence-city');
        sel.value = a.dataset.jumpCity;
        sel.dispatchEvent(new Event('change'));
      });
    });
  }

  // 4. Hotel Portfolio
  function renderHotels() {
    const ceiling = DATA.meta.hotelCeiling;
    const total = DATA.budget.verifiedFx.hotels;
    const pct = Math.min(100, (total / ceiling) * 100);
    document.getElementById('hotel-ceiling-text').textContent = `${money(total)} / $20,000`;
    document.getElementById('hotel-ceiling-bar').style.width = `${pct.toFixed(1)}%`;
    document.getElementById('hotel-ceiling-note').textContent = `${pct.toFixed(1)}% of ceiling · ${money(ceiling - total)} headroom remaining (owner-verified FX)`;

    const grid = document.getElementById('hotel-grid');
    grid.innerHTML = DATA.hotels.map((h) => `
      <article class="hotel-card reveal">
        <div class="hotel-cover">
          <img src="${assetUrl(h.cover)}" alt="${esc(h.name)}" loading="lazy" />
          <span class="hotel-city-tag">${esc(h.city)} · ${h.nights} Nights</span>
        </div>
        <div class="hotel-body">
          <div class="hotel-top-line">
            <div>
              <h3>${esc(h.name)}</h3>
              <p class="hotel-addr">${esc(h.address)}</p>
            </div>
            <div class="hotel-price">
              <strong>${esc(h.localPrice)}</strong>
              <small>≈ ${money(h.usdEstimate)} USD</small>
            </div>
          </div>
          <div class="hotel-facts">
            <div><span>Dates</span>${esc(h.dates)}</div>
            <div><span>Breakfast</span>${esc(h.breakfast)}</div>
            <div><span>Room</span>${esc(h.room)}</div>
            <div><span>Status</span>${statusBadge(h.verification)}</div>
          </div>
          <p style="font-size:0.78rem; color:var(--text-light-muted); margin:0;">${esc(h.priceBreakdown)}</p>
          <div class="hotel-amenities">${h.amenities.map((a) => `<span>${esc(a)}</span>`).join('')}</div>
          <div class="hotel-thumbs">
            ${h.evidencePaths.map((p, idx) => `
              <button data-hotel="${h.cityKey}" data-idx="${idx}" title="Inspect screenshot">
                <img src="${assetUrl(p)}" alt="${esc(h.name)} evidence" loading="lazy" />
              </button>
            `).join('')}
          </div>
        </div>
      </article>
    `).join('');

    grid.querySelectorAll('.hotel-thumbs button').forEach((btn) => {
      btn.addEventListener('click', () => {
        const h = DATA.hotels.find((x) => x.cityKey === btn.dataset.hotel);
        openLightbox(h.evidencePaths.map(findEvidence), Number(btn.dataset.idx));
      });
    });
  }

  // 5. Transport (Flights & Train)
  function renderTransport() {
    const grid = document.getElementById('transport-grid');
    grid.innerHTML = DATA.transport.map((t) => `
      <article class="flight-card reveal">
        <div class="flight-head">
          <span class="leg-pill">LEG ${esc(t.leg)} · ${esc(t.mode)} · ${esc(t.date)}</span>
          <div style="display:flex; align-items:center; gap:10px;">
            ${statusBadge('verified')}
            <span class="flight-fare">${money(t.fareUsd)}</span>
          </div>
        </div>
        <div class="flight-route">
          <div class="pt"><strong>${esc(t.from)}</strong><span>${esc(t.depart)}</span></div>
          <div class="flight-arrow"><div></div>${esc(t.duration)}</div>
          <div class="pt end"><strong>${esc(t.to)}</strong><span>${esc(t.arrive)}</span></div>
        </div>
        <div class="flight-meta">
          <div><b>Carrier:</b> ${esc(t.carrier)}</div>
          <div><b>Service #:</b> ${esc(t.flightNo)}</div>
          <div><b>Aircraft/Class:</b> ${esc(t.aircraft)} · ${esc(t.cabin)}</div>
          <div><b>Terminals:</b> ${esc(t.terminals)}</div>
          <div style="grid-column:span 2;"><b>Baggage &amp; Notes:</b> ${esc(t.baggage)} — ${esc(t.notes)}</div>
        </div>
        <div class="proof-row">
          ${t.evidencePaths.map((p, idx) => `
            <button class="proof-chip" data-leg="${t.leg}" data-idx="${idx}">View Proof ${idx + 1} ↗</button>
          `).join('')}
        </div>
      </article>
    `).join('');

    grid.querySelectorAll('.proof-chip').forEach((btn) => {
      btn.addEventListener('click', () => {
        const leg = DATA.transport.find((x) => x.leg === btn.dataset.leg);
        openLightbox(leg.evidencePaths.map(findEvidence), Number(btn.dataset.idx));
      });
    });
  }

  // 6. Airport & Station Transfers
  function renderTransfers() {
    const list = document.getElementById('transfer-list');
    list.innerHTML = DATA.transfers.map((tr, idx) => `
      <article class="transfer-row reveal">
        <div>
          <span class="lbl">DATE</span>
          <strong>${esc(tr.date)}</strong>
        </div>
        <div>
          <span class="lbl">TRANSFER ROUTE</span>
          <strong>${esc(tr.route)}</strong>
          <small>${esc(tr.vehicle)}</small>
        </div>
        <div>
          <span class="lbl">PICKUP TIME</span>
          <strong style="color:var(--gold-bright);">${esc(tr.pickup)}</strong>
          <small>${tr.dropoff !== '—' ? `Drop-off: ${esc(tr.dropoff)}` : 'See quote notes'}</small>
          <div style="margin-top:4px;">${tr.status === 'verified' ? statusBadge('verified') : statusBadge('planned')}</div>
        </div>
        <div>
          <span class="lbl">LINKED DEPARTURE</span>
          <strong>${esc(tr.linkedEvent)}</strong>
          <small>${esc(tr.note)}</small>
        </div>
        <div>
          <span class="lbl">FARE</span>
          ${tr.amount > 0
            ? `<div class="transfer-price">${esc(tr.localPrice)}</div><small>≈ ${money(tr.usdEstimate)} USD</small>`
            : `<div class="transfer-price">${esc(tr.localPrice)}</div><small>Metered local fare</small>`
          }
        </div>
        <div style="text-align:right;">
          ${tr.screenshot
            ? `<button class="chip-btn" data-tr="${idx}">View Quote</button>`
            : `<span style="font-size:0.7rem; color:var(--text-light-muted);">No capture</span>`
          }
        </div>
      </article>
    `).join('');

    list.querySelectorAll('[data-tr]').forEach((btn) => {
      btn.addEventListener('click', () => {
        const tr = DATA.transfers[Number(btn.dataset.tr)];
        openLightbox([findEvidence(tr.screenshot)], 0);
      });
    });
  }

  // 7. Activities & Attractions
  function renderActivities() {
    const filters = document.getElementById('activity-filters');
    const grid = document.getElementById('activity-grid');
    let activeCity = '';

    filters.innerHTML = [['', 'All Cities'], ...DATA.destinations.map((d) => [d.key, d.name])]
      .map(([k, l]) => `<button class="pill ${k === '' ? 'active' : ''}" data-city="${k}">${esc(l)}</button>`)
      .join('');

    function draw() {
      const items = DATA.activities.filter((a) => !activeCity || a.cityKey === activeCity);
      grid.innerHTML = items.map((a, idx) => `
        <article class="activity-card">
          ${a.img
            ? `<div class="activity-img" data-img="${esc(a.img)}"><img src="${assetUrl(a.img)}" alt="${esc(a.name)}" loading="lazy" /></div>`
            : `<div class="activity-img no-img">CONTINGENCY BUFFER</div>`
          }
          <div class="activity-body">
            <div class="activity-top">
              <span class="activity-city">${esc(a.city)}</span>
              <span class="activity-price">${esc(a.localPrice)}</span>
            </div>
            <h4>${esc(a.name)}</h4>
            <span class="activity-when">${esc(a.dateTime)}</span>
            <p class="activity-note">${esc(a.note)}</p>
            <div style="margin-top:auto; padding-top:8px;">${statusBadge(a.status)}</div>
          </div>
        </article>
      `).join('');
      grid.querySelectorAll('[data-img]').forEach((el) =>
        el.addEventListener('click', () => openLightbox([findEvidence(el.dataset.img)], 0))
      );
    }

    filters.addEventListener('click', (e) => {
      const b = e.target.closest('.pill');
      if (!b) return;
      activeCity = b.dataset.city;
      filters.querySelectorAll('.pill').forEach((p) => p.classList.toggle('active', p === b));
      draw();
    });
    draw();
  }

  // 8. Restaurant Itinerary & Halal Matrix
  function renderDining() {
    const cityWrap = document.getElementById('dining-city-filters');
    const halalSel = document.getElementById('dining-halal-filter');
    const grid = document.getElementById('dining-grid');
    let activeCity = '';

    cityWrap.innerHTML = [['', 'All Cities'], ...DATA.destinations.map((d) => [d.key, d.name])]
      .map(([k, l]) => `<button class="pill ${k === '' ? 'active' : ''}" data-city="${k}">${esc(l)}</button>`)
      .join('');

    function draw() {
      const tier = halalSel.value;
      const items = DATA.restaurants.filter((r) => {
        if (activeCity && r.cityKey !== activeCity) return false;
        if (!tier) return true;
        if (tier === 'avs_certified') return r.certTier === 'avs_certified';
        if (tier === 'halal_choices') return r.halalTier === 'halal_choices' || r.halalTier === 'halal_request';
        return r.halalTier === tier;
      });
      if (!items.length) {
        grid.innerHTML = `<p class="muted-light">No restaurants match the selected filter.</p>`;
        return;
      }
      grid.innerHTML = items.map((r) => `
        <article class="dining-card">
          <div>
            <div class="dining-meta">${esc(r.city)} · ${esc(r.date)} · ${esc(r.meal)}</div>
            <h4>${esc(r.name)}</h4>
            <p class="dining-cuisine">${esc(r.cuisine)}</p>
            <p class="dining-note">${esc(r.note)}</p>
            <p class="dining-cert"><strong>Certification:</strong> ${esc(r.certStatus || 'Not specified')}</p>
            <div class="dining-badges">
              <span class="badge halal-${esc(r.halalTier)}">${esc(r.halalLabel)}</span>
              ${r.halalTier === 'halal_100' ? statusBadge('verified') : ''}
              ${r.certTier === 'avs_certified' ? '<span class="badge halal-avs-pill">AVS Certified</span>' : ''}
            </div>
          </div>
          ${r.evidence
            ? `<button class="dining-thumb" data-ev="${esc(r.evidence)}" title="View restaurant screenshot"><img src="${assetUrl(r.evidence)}" alt="${esc(r.name)}" loading="lazy" /></button>`
            : ''
          }
        </article>
      `).join('');
      grid.querySelectorAll('.dining-thumb').forEach((btn) =>
        btn.addEventListener('click', () => openLightbox([findEvidence(btn.dataset.ev)], 0))
      );
    }

    cityWrap.addEventListener('click', (e) => {
      const b = e.target.closest('.pill');
      if (!b) return;
      activeCity = b.dataset.city;
      cityWrap.querySelectorAll('.pill').forEach((p) => p.classList.toggle('active', p === b));
      draw();
    });
    halalSel.addEventListener('change', draw);
    draw();
  }

  // 9. Budget Breakdown + SVG Donut
  function renderBudget() {
    const modeBtns = document.querySelectorAll('.budget-toggle .toggle-btn');
    const barsWrap = document.getElementById('budget-bars');
    const donutWrap = document.getElementById('budget-donut');
    const fxFoot = document.getElementById('fx-footnote');
    if (fxFoot) {
      fxFoot.textContent = 'FX rates used: 1 EUR = $1.08 · 1 CHF = $1.13 · 1 PLN = $0.25 · 1 NPR = $0.0074 USD';
    }

    function draw(mode) {
      const b = DATA.budget[mode];
      const total = b.total;
      const cats = [
        { name: 'Hotels (7 stays · 17 nights)', value: b.hotels, color: '#c9a96c', note: mode === 'verifiedFx' ? '€8,792.06 + CHF 760 + PLN 2,333 + $396.49' : 'Project brief baseline total' },
        { name: 'Flights, Train & Transfers', value: b.transport, color: '#2b475c', note: mode === 'verifiedFx' ? '$9,084.82 flights/train + €566.33 + CHF 270 transfers' : 'Project brief baseline total' },
        { name: 'Food Allowance (Confirmed Budget)', value: b.food, color: '#5c6e58', note: 'Personally checked and confirmed by the project owner' },
        { name: 'Activities & Monuments', value: b.activities, color: '#8f5d47', note: mode === 'verifiedFx' ? 'Includes $50 Kathmandu activity buffer' : 'Project brief baseline total' },
      ];

      document.getElementById('budget-mode-label').textContent = b.label.toUpperCase();
      document.getElementById('budget-grand-total').textContent = money(total);
      document.getElementById('budget-remaining').textContent =
        `${money(DATA.meta.budgetTarget - total)} under $45,000 target · ${money(DATA.meta.budgetMax - total)} under $50,000 max`;

      const tPct = (total / DATA.meta.budgetTarget) * 100;
      const mPct = (total / DATA.meta.budgetMax) * 100;
      document.getElementById('bench-target-pct').textContent = `${tPct.toFixed(1)}%`;
      document.getElementById('bench-target-bar').style.width = `${Math.min(100, tPct).toFixed(1)}%`;
      document.getElementById('bench-max-pct').textContent = `${mPct.toFixed(1)}%`;
      document.getElementById('bench-max-bar').style.width = `${Math.min(100, mPct).toFixed(1)}%`;

      barsWrap.innerHTML = cats.map((c) => {
        const share = (c.value / total) * 100;
        return `
          <div class="b-row">
            <div class="b-head">
              <span><i class="b-dot" style="background:${c.color}"></i>${esc(c.name)}</span>
              <strong>${money(c.value)}</strong>
            </div>
            <div class="progress-track light"><div class="progress-fill" style="width:${share.toFixed(1)}%; background:${c.color};"></div></div>
            <div class="b-meta">${share.toFixed(1)}% of total · ${esc(c.note)}</div>
          </div>
        `;
      }).join('');

      // SVG Donut Chart
      const r = 82, cx = 115, cy = 115, circ = 2 * Math.PI * r;
      let offset = 0;
      const segs = cats.map((c) => {
        const frac = c.value / total;
        const dash = frac * circ;
        const el = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="${c.color}" stroke-width="26" stroke-dasharray="${dash} ${circ - dash}" stroke-dashoffset="${-offset}" transform="rotate(-90 ${cx} ${cy})"></circle>`;
        offset += dash;
        return el;
      }).join('');
      donutWrap.innerHTML = `
        <svg viewBox="0 0 230 230" aria-label="Budget allocation donut chart">
          ${segs}
          <text x="115" y="109" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="10" fill="#656056" letter-spacing="1.6">TOTAL</text>
          <text x="115" y="131" text-anchor="middle" font-family="Cormorant Garamond, serif" font-size="24" font-weight="600" fill="#1c1b18">$${(total / 1000).toFixed(1)}K</text>
        </svg>
      `;
    }

    modeBtns.forEach((b) => b.addEventListener('click', () => {
      modeBtns.forEach((x) => x.classList.toggle('active', x === b));
      draw(b.dataset.mode);
    }));
    draw('verifiedFx');
  }

  // 10. Full Evidence Gallery (230 images, search + filter + pagination + lightbox)
  function renderEvidenceGallery() {
    const search = document.getElementById('evidence-search');
    const citySel = document.getElementById('evidence-city');
    const catSel = document.getElementById('evidence-category');
    const keyOnly = document.getElementById('evidence-highlighted-only');
    const grid = document.getElementById('evidence-grid');
    const countEl = document.getElementById('evidence-count');
    const loadMoreBtn = document.getElementById('evidence-load-more');
    let limit = 48;
    let currentFiltered = [];

    function draw() {
      const q = search.value.trim().toLowerCase();
      currentFiltered = DATA.evidence.filter((e) => {
        if (citySel.value && e.cityKey !== citySel.value) return false;
        if (catSel.value && e.category !== catSel.value) return false;
        if (keyOnly.checked && !e.isHighlighted) return false;
        if (q && ![e.city, e.category, e.tag, e.filename, e.caption].join(' ').toLowerCase().includes(q)) return false;
        return true;
      });
      countEl.textContent = `Showing ${Math.min(limit, currentFiltered.length)} of ${currentFiltered.length} matching screenshots (${DATA.evidence.length} total)`;
      const slice = currentFiltered.slice(0, limit);
      grid.innerHTML = slice.map((ev, idx) => `
        <button class="ev-card" data-idx="${idx}">
          <div class="ev-thumb"><img src="${assetUrl(ev.path)}" alt="${esc(ev.filename)}" loading="lazy" /></div>
          <div class="ev-info">
            <div class="ev-top">
              <span class="ev-tag">${esc(ev.tag)}</span>
              ${statusBadge(ev.status)}
            </div>
            <div class="ev-cap">${esc(ev.caption)}</div>
          </div>
        </button>
      `).join('');
      loadMoreBtn.hidden = currentFiltered.length <= limit;
      loadMoreBtn.textContent = `Load More (${currentFiltered.length - limit} remaining)`;
      grid.querySelectorAll('.ev-card').forEach((card) =>
        card.addEventListener('click', () => openLightbox(currentFiltered, Number(card.dataset.idx)))
      );
    }

    [search, citySel, catSel, keyOnly].forEach((el) =>
      el.addEventListener(el.type === 'search' ? 'input' : 'change', () => { limit = 48; draw(); })
    );
    loadMoreBtn.addEventListener('click', () => { limit += 60; draw(); });
    draw();
  }

  // Boot
  Promise.all([
    fetch('grand_data.json').then((r) => { if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); }),
    fetch('world_map.json').then((r) => { if (!r.ok) throw new Error(`HTTP ${r.status}`); return r.json(); }),
  ])
    .then(([json, mapJson]) => {
      DATA = json;
      WORLD_MAP = mapJson;
      renderRouteMap();
      renderItinerary();
      renderDestinations();
      renderHotels();
      renderTransport();
      renderTransfers();
      renderActivities();
      renderDining();
      renderBudget();
      renderEvidenceGallery();
      setupObservers();
    })
    .catch((err) => {
      console.error(err);
      document.body.insertAdjacentHTML(
        'afterbegin',
        `<div style="background:#8a433d;color:#fff;padding:16px;text-align:center;font-size:14px;">Unable to load grand_data.json. Please serve the <code>website/</code> folder over HTTP (e.g., <code>python -m http.server 8000</code>).</div>`
      );
    });
})();
