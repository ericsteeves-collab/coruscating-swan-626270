/* Palliser Grid — site interactions */

(function () {
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));

  /* ---------- Header scroll state ---------- */
  const header = $('.site-header');
  if (header) {
    const onScroll = () => {
      if (window.scrollY > 8) header.classList.add('is-scrolled');
      else header.classList.remove('is-scrolled');
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- Mobile nav ---------- */
  const hamburger = $('.nav-hamburger');
  const drawer = $('.nav-drawer');
  if (hamburger && drawer) {
    const toggle = (open) => {
      const isOpen = open ?? !drawer.classList.contains('is-open');
      drawer.classList.toggle('is-open', isOpen);
      hamburger.classList.toggle('is-open', isOpen);
      hamburger.setAttribute('aria-expanded', String(isOpen));
      document.body.style.overflow = isOpen ? 'hidden' : '';
    };
    hamburger.addEventListener('click', () => toggle());
    $$('.nav-drawer a').forEach(a => a.addEventListener('click', () => toggle(false)));
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && drawer.classList.contains('is-open')) toggle(false);
    });
  }

  /* ---------- Scroll reveal ---------- */
  const revealItems = $$('.reveal');
  if ('IntersectionObserver' in window && revealItems.length) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add('is-visible');
          io.unobserve(e.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealItems.forEach(el => io.observe(el));
  } else {
    revealItems.forEach(el => el.classList.add('is-visible'));
  }

  /* ---------- Count up on view (fallback only — motion.js owns this when loaded) ---------- */
  const counters = window.gsap ? [] : $$('[data-count]');
  const animateCount = (el) => {
    const target = parseFloat(el.dataset.count);
    const decimals = parseInt(el.dataset.decimals || '0', 10);
    const duration = parseInt(el.dataset.duration || '1600', 10);
    const prefix = el.dataset.prefix || '';
    const suffix = el.dataset.suffix || '';
    const startTime = performance.now();
    const format = (n) => prefix + n.toLocaleString('en-US', {
      minimumFractionDigits: decimals, maximumFractionDigits: decimals,
    }) + suffix;
    const tick = (now) => {
      const t = Math.min(1, (now - startTime) / duration);
      // ease out cubic
      const eased = 1 - Math.pow(1 - t, 3);
      const value = target * eased;
      el.textContent = format(decimals ? value : Math.round(value));
      if (t < 1) requestAnimationFrame(tick);
      else el.textContent = format(target);
    };
    requestAnimationFrame(tick);
  };
  if ('IntersectionObserver' in window && counters.length) {
    const cIO = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          animateCount(e.target);
          cIO.unobserve(e.target);
        }
      });
    }, { threshold: 0.4 });
    counters.forEach(c => cIO.observe(c));
  }

  /* ---------- Tri-toggle tabs ---------- */
  const tabBtns = $$('.tab-btn');
  if (tabBtns.length) {
    tabBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        const group = btn.closest('.tabs-group');
        if (!group) return;
        const target = btn.dataset.tab;
        $$('.tab-btn', group).forEach(b => {
          const active = b.dataset.tab === target;
          b.classList.toggle('active', active);
          b.setAttribute('aria-selected', String(active));
        });
        $$('.tab-panel', group).forEach(p => {
          p.classList.toggle('active', p.dataset.panel === target);
        });
      });
    });
  }

  /* ---------- Phase card expand ---------- */
  $$('.phase-card').forEach(card => {
    card.addEventListener('click', (e) => {
      if (e.target.closest('a')) return;
      card.classList.toggle('is-open');
      const tog = $('.phase-toggle span', card);
      if (tog) tog.textContent = card.classList.contains('is-open') ? 'Collapse' : 'Expand';
    });
    card.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        card.click();
      }
    });
  });

  /* ---------- Contact / data-room form (local) ---------- */
  $$('form[data-local="true"]').forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const status = form.querySelector('.form-status');
      if (status) {
        status.textContent = 'Thanks — we received your message. We\'ll be in touch from hello@pallisergrid.com.';
        status.style.color = '#FEB101';
      }
      form.reset();
    });
  });

  /* ---------- Newsletter ---------- */
  $$('.newsletter').forEach(form => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const input = form.querySelector('input');
      const original = input.placeholder;
      input.value = '';
      input.placeholder = 'Subscribed ✓';
      setTimeout(() => { input.placeholder = original; }, 3500);
    });
  });

  /* ---------- Year stamp ---------- */
  const yr = document.getElementById('year');
  if (yr) yr.textContent = new Date().getFullYear();
})();
