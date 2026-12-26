import { el } from './elementos.js';

/**
 * Editor de código sem biblioteca: um <textarea> transparente por cima do <pre>
 * colorido pelo Prism. Quem dá o tamanho é o <pre>, então os dois nunca desalinham.
 */
export function criarEditor(codigo, { rotulo, aoMudar, aoRodar }) {
  const code = el('code', { classe: 'language-python' });
  const area = el('textarea', {
    'aria-label': rotulo,
    title: 'Ctrl+Enter roda. Esc e depois Tab sai do editor.',
    spellcheck: 'false',
    autocapitalize: 'off',
    autocomplete: 'off',
    wrap: 'off',
  });
  const raiz = el('div', { classe: 'editor' }, el('div', { classe: 'editor-camadas' }, el('pre', { 'aria-hidden': 'true' }, code), area));

  function pintar() {
    code.textContent = area.value + '\n'; // sem isso o <pre> perde a última linha vazia
    window.Prism?.highlightElement(code);
  }

  // setRangeText apagaria o desfazer (Ctrl+Z); insertText preserva
  function inserir(texto) {
    if (!document.execCommand('insertText', false, texto)) {
      area.setRangeText(texto, area.selectionStart, area.selectionEnd, 'end');
      area.dispatchEvent(new Event('input'));
    }
  }

  area.addEventListener('input', () => {
    pintar();
    aoMudar?.(area.value);
  });

  // Tab indenta, mas prenderia quem navega por teclado: Esc libera o próximo Tab
  let tabLiberado = false;
  area.addEventListener('blur', () => { tabLiberado = false; });
  area.addEventListener('keydown', e => {
    if (e.isComposing) return;
    if (e.key === 'Escape') {
      tabLiberado = true;
    } else if (e.key === 'Tab' && !e.shiftKey && !tabLiberado) {
      e.preventDefault();
      inserir('    ');
    } else if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) {
      e.preventDefault();
      aoRodar?.();
    } else if (e.key === 'Enter') {
      e.preventDefault();
      const linha = area.value.slice(0, area.selectionStart).split('\n').pop();
      const recuo = linha.match(/^ */)[0] + (linha.trimEnd().endsWith(':') ? '    ' : '');
      inserir('\n' + recuo);
    }
  });

  area.value = codigo;
  pintar();

  return {
    raiz,
    area,
    get codigo() { return area.value; },
    set codigo(texto) {
      area.value = texto;
      pintar();
    },
  };
}
