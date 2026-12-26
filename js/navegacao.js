// Tudo que depende da rolagem ou da posição na página.
// --header-height posiciona a sidebar sticky; --scroll-offset compensa o que fica
// fixo no topo (no mobile a faixa de navegação também é sticky).
const compactNavQuery = window.matchMedia('(max-width: 1023px)');

export function updateHeaderHeight() {
  const header = document.querySelector('header');
  if (!header) return;
  const headerHeight = header.getBoundingClientRect().height;
  const sidebar = document.querySelector('.sidebar');
  const stripHeight = compactNavQuery.matches && sidebar ? sidebar.getBoundingClientRect().height : 0;

  const root = document.documentElement.style;
  root.setProperty('--header-height', headerHeight + 'px');
  root.setProperty('--scroll-offset', headerHeight + stripHeight + 16 + 'px');
}

window.addEventListener('resize', updateHeaderHeight);

export function initProgressBar() {
  const bar = document.getElementById('progress-bar');
  if (!bar) return;

  function updateProgress() {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
    bar.style.width = pct + '%';
  }

  window.addEventListener('scroll', updateProgress, { passive: true });
  updateProgress();
}

export function initBackToTop() {
  const btn = document.getElementById('back-to-top');
  if (!btn) return;

  window.addEventListener('scroll', () => {
    btn.classList.toggle('visible', window.scrollY > 300);
  }, { passive: true });

  btn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

export function initNavActiveState() {
  const nav = document.querySelector('nav');
  const navLinks = document.querySelectorAll('nav a[href^="#"]');
  const sections = document.querySelectorAll('main section[id]');
  if (!nav || !sections.length) return;

  // Rola só o próprio nav (nunca a janela) para manter o link ativo visível
  function revealInNav(link) {
    const navRect = nav.getBoundingClientRect();
    const linkRect = link.getBoundingClientRect();
    if (compactNavQuery.matches) {
      const delta = linkRect.left - navRect.left - (navRect.width - linkRect.width) / 2;
      nav.scrollBy({ left: delta, behavior: 'smooth' });
    } else {
      const scroller = nav.closest('.sidebar');
      if (!scroller) return;
      const box = scroller.getBoundingClientRect();
      if (linkRect.top < box.top || linkRect.bottom > box.bottom) {
        scroller.scrollBy({ top: linkRect.top - box.top - box.height / 2, behavior: 'smooth' });
      }
    }
  }

  // Seção ativa = a última cujo topo já passou da área fixa do topo
  // (header + faixa de nav no mobile). No fim da página, a última visível.
  let currentId = null;

  function updateActive() {
    const offset = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--scroll-offset')) || 0;
    const visible = [...sections].filter(s => !s.classList.contains('hidden'));
    let current = null;

    for (const section of visible) {
      if (section.getBoundingClientRect().top - offset <= 24) current = section;
      else break;
    }

    const atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
    if (atBottom && visible.length) current = visible[visible.length - 1];

    const id = current ? current.id : null;
    if (id === currentId) return;
    currentId = id;

    navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + id));
    const activeLink = id && nav.querySelector(`a[href="#${id}"]`);
    if (activeLink) revealInNav(activeLink);
  }

  let ticking = false;
  window.addEventListener('scroll', () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      updateActive();
    });
  }, { passive: true });
  window.addEventListener('resize', updateActive);
  updateActive();
}

export function initNavScrollIndicator() {
  const wrapper = document.querySelector('.nav-wrapper');
  const nav = document.querySelector('nav');
  if (!wrapper || !nav) return;

  function checkScroll() {
    const atEnd = nav.scrollLeft + nav.clientWidth >= nav.scrollWidth - 4;
    wrapper.classList.toggle('at-end', atEnd);
  }

  nav.addEventListener('scroll', checkScroll, { passive: true });
  window.addEventListener('resize', checkScroll);
  checkScroll();
}

export function initKeyboardShortcuts() {
  const input = document.getElementById('search-input');
  if (!input) return;

  document.addEventListener('keydown', e => {
    // "/", Ctrl+K e Cmd+K focam o campo de busca
    const isTyping = ['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName);
    if (!isTyping && e.key === '/') {
      e.preventDefault();
      input.focus();
      input.select();
      return;
    }
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
      e.preventDefault();
      input.focus();
      input.select();
    }
  });
}

export function initSectionAnchors() {
  const linkIcon = `<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/>
    <path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>
  </svg>`;

  document.querySelectorAll('section[id] h2').forEach(h2 => {
    const sectionId = h2.closest('section').id;

    const btn = document.createElement('button');
    btn.className = 'anchor-btn';
    btn.setAttribute('aria-label', 'Copiar link desta seção');
    btn.innerHTML = linkIcon;

    btn.addEventListener('click', async () => {
      const url = `${location.origin}${location.pathname}#${sectionId}`;
      try {
        await navigator.clipboard.writeText(url);
        showAnchorTooltip(btn, 'Link copiado!');
      } catch {
        showAnchorTooltip(btn, 'Erro ao copiar');
      }
    });

    h2.appendChild(btn);
  });
}

function showAnchorTooltip(btn, text) {
  // Remove tooltip anterior se houver
  btn.querySelector('.anchor-tooltip')?.remove();

  const tip = document.createElement('span');
  tip.className = 'anchor-tooltip';
  tip.setAttribute('role', 'tooltip');
  tip.textContent = text;
  btn.appendChild(tip);

  setTimeout(() => tip.remove(), 2000);
}
