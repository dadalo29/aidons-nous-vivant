// Aidons Nous Vivant : menu mobile, copie du numéro, formulaire de contact
{
  const b = document.getElementById('burger'), r = document.documentElement;
  const set = o => { r.classList.toggle('open', o); b.setAttribute('aria-expanded', o); b.textContent = o ? 'Fermer' : 'Menu'; };
  b.addEventListener('click', () => set(!r.classList.contains('open')));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && r.classList.contains('open')) { set(false); b.focus(); } });

  const h = () => r.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', h, { passive: true }); h();

  document.querySelectorAll('[data-copie]').forEach(c => c.addEventListener('click', () => {
    navigator.clipboard.writeText(c.dataset.copie).then(() => { c.textContent = 'Numéro copié'; }, () => {});
  }));

  const f = document.getElementById('cform');
  if (f) f.addEventListener('submit', e => {
    e.preventDefault();
    const v = id => document.getElementById(id).value;
    location.href = 'mailto:contact@anv-asso.org?subject=' + encodeURIComponent(v('cf-suj'))
      + '&body=' + encodeURIComponent(v('cf-msg') + '\n\n' + v('cf-nom'));
  });

  // Défilé des actions
  const rail = document.querySelector('.rail');
  const calme = matchMedia('(prefers-reduced-motion:reduce)').matches;
  document.querySelectorAll('[data-dir]').forEach(x => x.addEventListener('click', () =>
    rail.scrollBy({ left: x.dataset.dir * (rail.firstElementChild.offsetWidth + 16), behavior: calme ? 'auto' : 'smooth' })));

  // Les chiffres comptent une fois, à leur arrivée à l'écran (la valeur finale est déjà dans la page)
  if (!calme && 'IntersectionObserver' in window) {
    const vu = new IntersectionObserver(l => l.forEach(({ isIntersecting, target }) => {
      if (!isIntersecting) return;
      vu.unobserve(target);
      const fin = +target.dataset.n, txt = target.textContent, t0 = performance.now();
      const pas = t => {
        const k = Math.max(0, Math.min(1, (t - t0) / 900));
        target.textContent = k < 1 ? Math.round(fin * (1 - (1 - k) ** 3)).toLocaleString('fr-FR') : txt;
        if (k < 1) requestAnimationFrame(pas);
      };
      requestAnimationFrame(pas);
    }), { threshold: .6 });
    document.querySelectorAll('[data-n]').forEach(n => vu.observe(n));
  }
}
