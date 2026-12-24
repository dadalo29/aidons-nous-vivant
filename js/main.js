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
}
