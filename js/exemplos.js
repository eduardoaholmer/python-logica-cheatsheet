import { criarEditor } from './editor.js';
import { botao, el, ocupar } from './elementos.js';
import { rodarPython } from './python.js';
import { mostrarSaida } from './saida.js';

function botaoCopiar(titulo, lerCodigo) {
  const rotulo = titulo ? `Copiar código: ${titulo}` : 'Copiar código do bloco';
  let volta;

  const b = botao('Copiar', 'copy-btn', async () => {
    let estado = ['success', 'Copiado!'];
    try {
      await navigator.clipboard.writeText(lerCodigo());
    } catch {
      estado = ['error', 'Erro ao copiar'];
    }
    b.classList.add(estado[0]);
    b.textContent = estado[1];
    b.setAttribute('aria-label', estado[1]);
    clearTimeout(volta);
    volta = setTimeout(() => {
      b.classList.remove('success', 'error');
      b.textContent = 'Copiar';
      b.setAttribute('aria-label', rotulo);
    }, 2000);
  });
  b.setAttribute('aria-label', rotulo);
  return b;
}

/** Põe Rodar, Editar e Copiar em cada bloco de código dentro de `raiz`. */
export function prepararBlocos(raiz) {
  raiz.querySelectorAll('pre').forEach(pre => {
    const code = pre.querySelector('code');
    const original = code.textContent;
    const titulo = pre.closest('.card, .aula-parte')?.querySelector('.tag, h3')?.textContent.trim() ?? '';
    let editor = null;
    const lerCodigo = () => editor?.codigo ?? original;

    // Botão fica no wrapper (não no <pre>) para não rolar junto com o código
    const bloco = el('div', { classe: 'code-block' });
    pre.replaceWith(bloco);
    bloco.append(pre, botaoCopiar(titulo, lerCodigo));
    if (!code.classList.contains('language-python')) return; // diagramas não rodam

    const saida = el('div', { classe: 'saida', role: 'status' });
    saida.hidden = true;

    const rodar = botao('Rodar', 'acao rodar', () =>
      ocupar(rodar, async () => mostrarSaida(saida, await rodarPython(lerCodigo()))));
    rodar.setAttribute('aria-label', `Rodar: ${titulo}`);

    const editar = botao('Editar', 'acao', () => {
      if (editor) {
        editor.raiz.replaceWith(pre);
        editor = null;
        saida.hidden = true;
        editar.textContent = 'Editar';
        return;
      }
      editor = criarEditor(original, { rotulo: `Editar código: ${titulo}`, aoRodar: () => rodar.click() });
      pre.replaceWith(editor.raiz);
      editor.area.focus();
      editar.textContent = 'Restaurar';
    });

    bloco.append(el('div', { classe: 'acoes' }, rodar, editar), saida);
  });
}
