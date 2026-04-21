/* Palliser Grid — Cinematic motion layer (GSAP + ScrollTrigger) */
(function () {
  'use strict';

  // Reduced motion gate
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!window.gsap || !window.ScrollTrigger) return;

  gsap.registerPlugin(ScrollTrigger);
  gsap.config({ nullTargetWarn: false });

  // Soft defaults — Apple-ish easing
  const easeOut = 'power3.out';
  const easeInOut = 'power2.inOut';

  const $  = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));

  /* ============================================================
     1. SPLIT TEXT — split .hero h1, .page-hero h1, .section-title
     into word-spans and char-spans for staggered reveals.
     ============================================================ */
  const splitToWords = (el) => {
    if (!el || el.dataset.split === 'true') return;
    const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    const nodes = [];
    let n; while ((n = walker.nextNode())) nodes.push(n);
    nodes.forEach(node => {
      const frag = document.createDocumentFragment();
      const parts = node.textContent.split(/(\s+)/);
      parts.forEach(part => {
        if (!part) return;
        if (/^\s+$/.test(part)) {
          frag.appendChild(document.createTextNode(part));
        } else {
          const wrap = document.createElement('span');
          wrap.className = 'word';
          const inner = document.createElement('span');
          inner.className = 'word-inner';
          inner.textContent = part;
          wrap.appendChild(inner);
          frag.appendChild(wrap);
        }
      });
      node.parentNode.replaceChild(frag, node);
    });
    el.dataset.split = 'true';
  };

  /* ============================================================
     2. HERO REVEAL — first paint cinematic entrance
     ============================================================ */
  const initHeroReveal = () => {
    const hero = $('.hero') || $('.page-hero');
    if (!hero) return;
    const eyebrow = hero.querySelector('.eyebrow');
    const h1 = hero.querySelector('h1');
    const lead = hero.querySelector('.lead, .hero-desc, p');
    const ctas = hero.querySelector('.hero-ctas, .cta-row');
    const bg = hero.querySelector('.hero-bg, .page-hero-bg');
    const grid = hero.querySelector('.page-hero-grid');

    if (h1) splitToWords(h1);

    if (prefersReduced) {
      gsap.set([eyebrow, h1, lead, ctas].filter(Boolean), { opacity: 1, y: 0 });
      return;
    }

    const tl = gsap.timeline({ defaults: { ease: easeOut } });

    if (bg) tl.fromTo(bg, { scale: 1.12, filter: 'brightness(0.55)' },
                          { scale: 1.0, filter: 'brightness(1)', duration: 2.2, ease: 'power2.out' }, 0);
    if (grid) tl.fromTo(grid, { opacity: 0 }, { opacity: 1, duration: 1.8 }, 0.2);

    if (eyebrow) tl.fromTo(eyebrow,
      { opacity: 0, y: 18, filter: 'blur(6px)' },
      { opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.9 }, 0.15);

    if (h1) {
      const words = h1.querySelectorAll('.word-inner');
      if (words.length) {
        tl.fromTo(words,
          { yPercent: 110, opacity: 0, rotateZ: 4 },
          { yPercent: 0, opacity: 1, rotateZ: 0, duration: 1.05, stagger: 0.06, ease: 'power4.out' }, 0.25);
      } else {
        tl.fromTo(h1, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 1 }, 0.3);
      }
    }

    if (lead) tl.fromTo(lead,
      { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.9 }, 0.55);

    if (ctas) tl.fromTo(ctas.children,
      { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.7, stagger: 0.08 }, 0.7);
  };

  /* ============================================================
     3. SCROLL-SCRUBBED HERO PARALLAX
     ============================================================ */
  const initHeroParallax = () => {
    if (prefersReduced) return;
    const hero = $('.hero') || $('.page-hero');
    if (!hero) return;
    const bg = hero.querySelector('.hero-bg, .page-hero-bg');
    const content = hero.querySelector('.container');
    if (bg) {
      gsap.to(bg, {
        yPercent: 28, scale: 1.08,
        ease: 'none',
        scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: true }
      });
    }
    if (content) {
      gsap.to(content, {
        yPercent: -12, opacity: 0.25,
        ease: 'none',
        scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom+=10% top', scrub: true }
      });
    }
  };

  /* ============================================================
     4. SECTION TITLE WORD REVEAL ON SCROLL
     ============================================================ */
  const initSectionTitles = () => {
    const titles = $$('.section-title, .section h2, .section h3.mt-4');
    titles.forEach(title => {
      if (title.closest('.hero, .page-hero')) return;
      splitToWords(title);
      const words = title.querySelectorAll('.word-inner');
      if (!words.length) return;
      if (prefersReduced) { gsap.set(words, { opacity: 1, yPercent: 0 }); return; }
      gsap.fromTo(words,
        { yPercent: 110, opacity: 0 },
        {
          yPercent: 0, opacity: 1, duration: 0.9, stagger: 0.04, ease: 'power4.out',
          scrollTrigger: { trigger: title, start: 'top 85%', toggleActions: 'play none none reverse' }
        });
    });
  };

  /* ============================================================
     5. EYEBROW CHOREOGRAPHY — numeral slides in, rule draws
     ============================================================ */
  const initEyebrows = () => {
    const eyebrows = $$('.eyebrow');
    eyebrows.forEach(eb => {
      if (eb.closest('.hero, .page-hero')) return;
      const num = eb.querySelector('.eyebrow-num');
      if (prefersReduced) return;
      const tl = gsap.timeline({
        scrollTrigger: { trigger: eb, start: 'top 88%', toggleActions: 'play none none reverse' }
      });
      if (num) {
        tl.fromTo(num, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.6, ease: easeOut }, 0);
      }
      tl.fromTo(eb, { '--eb-rule-scale': 0 }, { '--eb-rule-scale': 1, duration: 0.7, ease: easeInOut }, 0.1);
    });
  };

  /* ============================================================
     6. SCROLL-SCRUBBED COUNTERS — replace intersection triggers
     ============================================================ */
  const initScrubbedCounters = () => {
    const counters = $$('[data-count]');
    counters.forEach(el => {
      const target = parseFloat(el.dataset.count);
      const decimals = parseInt(el.dataset.decimals || '0', 10);
      const prefix = el.dataset.prefix || '';
      const suffix = el.dataset.suffix || '';
      const obj = { val: 0 };
      const format = (n) => prefix + n.toLocaleString('en-US', {
        minimumFractionDigits: decimals, maximumFractionDigits: decimals,
      }) + suffix;
      el.textContent = format(0);
      gsap.to(obj, {
        val: target,
        ease: 'power2.out',
        scrollTrigger: {
          trigger: el,
          start: 'top 92%',
          end: 'top 45%',
          scrub: 0.8,
        },
        onUpdate: () => {
          el.textContent = format(decimals ? obj.val : Math.round(obj.val));
        },
        onComplete: () => { el.textContent = format(target); }
      });
    });
  };

  /* ============================================================
     7. FULL-BLEED IMAGE PARALLAX + MASK REVEAL
     ============================================================ */
  const initImageParallax = () => {
    if (prefersReduced) return;
    const imgs = $$('.full-bleed-image, .split-img');
    imgs.forEach(img => {
      // Wrap in container so mask doesn't affect layout
      if (!img.parentElement.classList.contains('img-mask')) {
        const wrap = document.createElement('div');
        wrap.className = 'img-mask';
        img.parentNode.insertBefore(wrap, img);
        wrap.appendChild(img);
      }
      const wrap = img.parentElement;

      gsap.fromTo(wrap,
        { clipPath: 'inset(0 100% 0 0)' },
        {
          clipPath: 'inset(0 0% 0 0)',
          duration: 1.4, ease: 'power3.inOut',
          scrollTrigger: { trigger: wrap, start: 'top 88%', toggleActions: 'play none none none' }
        });

      gsap.fromTo(img,
        { scale: 1.18, yPercent: 6 },
        {
          scale: 1.0, yPercent: 0,
          ease: 'none',
          scrollTrigger: { trigger: wrap, start: 'top 95%', end: 'bottom 20%', scrub: true }
        });
    });
  };

  /* ============================================================
     8. CARDS — fade + lift as they enter viewport
     ============================================================ */
  const initCards = () => {
    const groups = [
      '.grid-3', '.grid-2', '.phase-rail', '.partner-grid',
      '.press-list', '.stat-callout', '.cards-row'
    ];
    groups.forEach(sel => {
      $$(sel).forEach(group => {
        const items = Array.from(group.children).filter(c => c.tagName !== 'SCRIPT');
        if (!items.length) return;
        if (prefersReduced) { gsap.set(items, { opacity: 1, y: 0 }); return; }
        gsap.fromTo(items,
          { opacity: 0, y: 36, filter: 'blur(4px)' },
          {
            opacity: 1, y: 0, filter: 'blur(0px)',
            duration: 0.95, stagger: 0.09, ease: 'power3.out',
            scrollTrigger: { trigger: group, start: 'top 85%', toggleActions: 'play none none reverse' }
          });
      });
    });
  };

  /* ============================================================
     9. PULL QUOTE DRAMA
     ============================================================ */
  const initQuotes = () => {
    const quotes = $$('.pull-quote, blockquote');
    quotes.forEach(q => {
      if (prefersReduced) return;
      gsap.fromTo(q,
        { opacity: 0, clipPath: 'inset(0 0 100% 0)' },
        {
          opacity: 1, clipPath: 'inset(0 0 0% 0)',
          duration: 1.4, ease: 'power3.out',
          scrollTrigger: { trigger: q, start: 'top 82%', toggleActions: 'play none none reverse' }
        });
    });
  };

  /* ============================================================
     10. HORIZONTAL-PIN PHASE RAIL — desktop only
     ============================================================ */
  const initPhaseRailPin = () => {
    if (prefersReduced) return;
    if (window.innerWidth < 900) return;
    const rail = $('.phase-rail-horizontal');
    if (!rail) return;
    const track = rail.querySelector('.phase-track');
    if (!track) return;
    const scrollDistance = () => track.scrollWidth - window.innerWidth + 160;
    gsap.to(track, {
      x: () => -scrollDistance(),
      ease: 'none',
      scrollTrigger: {
        trigger: rail,
        start: 'top top',
        end: () => '+=' + scrollDistance(),
        scrub: 0.6,
        pin: true,
        anticipatePin: 1,
        invalidateOnRefresh: true,
      }
    });
    // Fade progress bar
    const bar = rail.querySelector('.phase-progress-bar');
    if (bar) {
      gsap.to(bar, {
        scaleX: 1, ease: 'none',
        scrollTrigger: {
          trigger: rail,
          start: 'top top',
          end: () => '+=' + scrollDistance(),
          scrub: true,
        }
      });
    }
  };

  /* ============================================================
     11. PARTNER MARQUEE — infinite ticker
     ============================================================ */
  const initMarquee = () => {
    const marquees = $$('.marquee');
    marquees.forEach(m => {
      const track = m.querySelector('.marquee-track');
      if (!track) return;
      // duplicate for seamless loop
      if (!track.dataset.duped) {
        track.innerHTML += track.innerHTML;
        track.dataset.duped = 'true';
      }
      if (prefersReduced) return;
      const distance = track.scrollWidth / 2;
      gsap.to(track, {
        x: -distance,
        duration: distance / 50, // ~50 px/s
        ease: 'none',
        repeat: -1,
      });
    });
  };

  /* ============================================================
     12. MAGNETIC BUTTONS
     ============================================================ */
  const initMagnetic = () => {
    if (prefersReduced) return;
    if (window.matchMedia('(hover: none)').matches) return;
    const btns = $$('.btn-primary, .btn-ghost, .cta-large');
    btns.forEach(btn => {
      const strength = 0.25;
      btn.addEventListener('mousemove', (e) => {
        const rect = btn.getBoundingClientRect();
        const x = e.clientX - rect.left - rect.width / 2;
        const y = e.clientY - rect.top - rect.height / 2;
        gsap.to(btn, { x: x * strength, y: y * strength, duration: 0.4, ease: 'power3.out' });
      });
      btn.addEventListener('mouseleave', () => {
        gsap.to(btn, { x: 0, y: 0, duration: 0.6, ease: 'elastic.out(1, 0.4)' });
      });
    });
  };

  /* ============================================================
     13. AMBER CURSOR GLOW (subtle, desktop only)
     ============================================================ */
  const initCursorGlow = () => {
    if (prefersReduced) return;
    if (window.matchMedia('(hover: none)').matches) return;
    if (window.innerWidth < 900) return;
    const glow = document.createElement('div');
    glow.className = 'cursor-glow';
    glow.setAttribute('aria-hidden', 'true');
    document.body.appendChild(glow);
    const pos = { x: -999, y: -999 };
    const target = { x: -999, y: -999 };
    window.addEventListener('mousemove', (e) => {
      target.x = e.clientX; target.y = e.clientY;
    }, { passive: true });
    gsap.ticker.add(() => {
      pos.x += (target.x - pos.x) * 0.12;
      pos.y += (target.y - pos.y) * 0.12;
      glow.style.transform = `translate3d(${pos.x}px, ${pos.y}px, 0) translate(-50%, -50%)`;
    });
  };

  /* ============================================================
     14. SECTION SWEEP — amber hairline sweeps across as
     you cross a section boundary
     ============================================================ */
  const initSectionSweep = () => {
    if (prefersReduced) return;
    const sections = $$('.section, .section-sm');
    sections.forEach(sec => {
      const sweep = document.createElement('div');
      sweep.className = 'section-sweep';
      sweep.setAttribute('aria-hidden', 'true');
      sec.prepend(sweep);
      gsap.fromTo(sweep, { scaleX: 0, transformOrigin: 'left center' }, {
        scaleX: 1, duration: 1.2, ease: 'power3.inOut',
        scrollTrigger: { trigger: sec, start: 'top 90%', toggleActions: 'play none none reverse' }
      });
    });
  };

  /* ============================================================
     15. PHASE CARD EXPAND SMOOTH
     ============================================================ */
  const initPhaseCardMotion = () => {
    $$('.phase-card').forEach(card => {
      card.addEventListener('click', () => {
        ScrollTrigger.refresh();
      });
    });
  };

  /* ============================================================
     16. NAV SHRINK ON SCROLL (already in main.js, just enhance)
     ============================================================ */

  // Boot
  const boot = () => {
    initHeroReveal();
    initHeroParallax();
    initSectionTitles();
    initEyebrows();
    initScrubbedCounters();
    initImageParallax();
    initCards();
    initQuotes();
    initPhaseRailPin();
    initMarquee();
    initMagnetic();
    initCursorGlow();
    initSectionSweep();
    initPhaseCardMotion();
    // Let layout settle then refresh
    setTimeout(() => ScrollTrigger.refresh(), 300);
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }

  window.addEventListener('load', () => ScrollTrigger.refresh());
})();
