import { updateHeaderHeight } from './navegacao.js';

export function initSearch() {
  const input = document.getElementById('search-input');
  const clearBtn = document.querySelector('.search-clear');
  const noResults = document.getElementById('no-results');
  const statusEl = document.getElementById('search-status');
  const sections = document.querySelectorAll('main section');
  if (!input) return;

  // Texto pesquisável de cada card, sem o rótulo dos botões injetados ("Copiar")
  const cardText = new Map();
  document.querySelectorAll('main .card').forEach(card => {
    const clone = card.cloneNode(true);
    clone.querySelectorAll('button').forEach(b => b.remove());
    cardText.set(card, clone.textContent);
  });

  let debounceTimer = null;

  input.addEventListener('input', () => {
    clearBtn.classList.toggle('visible', input.value.length > 0);
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => applySearch(input.value.trim()), 150);
  });

  clearBtn.addEventListener('click', clearSearch);

  input.addEventListener('keydown', e => {
    if (e.key === 'Escape') clearSearch();
  });

  function clearSearch() {
    input.value = '';
    clearBtn.classList.remove('visible');
    applySearch('');
    input.blur();
    updateHeaderHeight();
  }

  function escapeRegex(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  // Remove todas as tags <mark> sem tocar em innerHTML (preserva event listeners)
  function removeAllMarks() {
    const marks = document.querySelectorAll('main mark');
    const parents = new Set();
    marks.forEach(mark => {
      parents.add(mark.parentNode);
      mark.parentNode.replaceChild(document.createTextNode(mark.textContent), mark);
    });
    parents.forEach(p => p.normalize());
  }

  // Envolve ocorrências com <mark> usando TreeWalker — nunca toca innerHTML
  function highlightTextNodes(element, regex) {
    const walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT, null);
    const textNodes = [];
    let node;
    while ((node = walker.nextNode())) {
      textNodes.push(node);
    }

    textNodes.forEach(textNode => {
      const text = textNode.textContent;
      regex.lastIndex = 0;
      if (!regex.test(text)) return;
      regex.lastIndex = 0;

      const frag = document.createDocumentFragment();
      let lastIndex = 0;
      let match;

      while ((match = regex.exec(text)) !== null) {
        if (match.index > lastIndex) {
          frag.appendChild(document.createTextNode(text.slice(lastIndex, match.index)));
        }
        const mark = document.createElement('mark');
        mark.textContent = match[0];
        frag.appendChild(mark);
        lastIndex = regex.lastIndex;
      }

      if (lastIndex < text.length) {
        frag.appendChild(document.createTextNode(text.slice(lastIndex)));
      }

      textNode.parentNode.replaceChild(frag, textNode);
    });
  }

  function applySearch(query) {
    removeAllMarks();

    if (!query) {
      sections.forEach(s => s.classList.remove('hidden'));
      document.querySelectorAll('.card').forEach(c => c.classList.remove('hidden'));
      if (noResults) noResults.classList.remove('visible');
      // Limpa anúncio
      if (statusEl) statusEl.textContent = '';
      updateHeaderHeight();
      return;
    }

    const testRegex = new RegExp(escapeRegex(query), 'i');
    let totalVisible = 0;

    sections.forEach(section => {
      const cards = section.querySelectorAll('.card');
      let sectionVisible = 0;

      cards.forEach(card => {
        if (testRegex.test(cardText.get(card) ?? card.textContent)) {
          card.classList.remove('hidden');
          sectionVisible++;

          const logicEl = card.querySelector('.logic-text');
          const tagEl = card.querySelector('.tag');
          if (logicEl) highlightTextNodes(logicEl, new RegExp(escapeRegex(query), 'gi'));
          if (tagEl) highlightTextNodes(tagEl, new RegExp(escapeRegex(query), 'gi'));
        } else {
          card.classList.add('hidden');
        }
      });

      if (sectionVisible > 0) {
        section.classList.remove('hidden');
        totalVisible += sectionVisible;
      } else {
        section.classList.add('hidden');
      }
    });

    if (noResults) noResults.classList.toggle('visible', totalVisible === 0);

    // Anuncia resultado para leitores de tela
    if (statusEl) {
      if (totalVisible === 0) {
        statusEl.textContent = `Nenhum resultado encontrado para "${query}".`;
      } else {
        statusEl.textContent = `${totalVisible} resultado${totalVisible > 1 ? 's' : ''} encontrado${totalVisible > 1 ? 's' : ''} para "${query}".`;
      }
    }

    updateHeaderHeight();
  }
}
