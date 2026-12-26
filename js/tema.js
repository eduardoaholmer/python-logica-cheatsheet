export function initThemeToggle() {
  const btn = document.getElementById('theme-toggle');
  if (!btn) return;

  const STORAGE_KEY = 'preferred-theme';

  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    const isDark = theme === 'dark';
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', isDark ? '#0b0b0d' : '#f6f5f1');
    btn.setAttribute('aria-label', `Alternar para tema ${isDark ? 'claro' : 'escuro'}`);
    btn.setAttribute('title', `Tema ${isDark ? 'claro' : 'escuro'}`);
  }

  // Tema já está no data-theme (definido pelo script inline no <head>)
  // Apenas sincroniza o estado do botão
  const current = document.documentElement.getAttribute('data-theme') || 'dark';
  applyTheme(current);

  btn.addEventListener('click', () => {
    const now = document.documentElement.getAttribute('data-theme') || 'dark';
    const next = now === 'dark' ? 'light' : 'dark';
    localStorage.setItem(STORAGE_KEY, next);
    applyTheme(next);
  });

  // Responde a mudança na preferência do sistema (só se o usuário não escolheu manualmente)
  window.matchMedia('(prefers-color-scheme: light)').addEventListener('change', e => {
    if (!localStorage.getItem(STORAGE_KEY)) {
      applyTheme(e.matches ? 'light' : 'dark');
    }
  });
}
