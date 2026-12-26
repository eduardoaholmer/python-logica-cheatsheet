import { criarEditor } from './editor.js';
import { botao, el, ocupar } from './elementos.js';
import { rodarPython } from './python.js';
import { mostrarTestes } from './saida.js';

const CHAVE = 'cola:desafios'; // { [id]: { codigo, resolvido } }

function lerProgresso() {
  try {
    return JSON.parse(localStorage.getItem(CHAVE)) ?? {};
  } catch {
    return {};
  }
}

const progresso = lerProgresso();

function salvar(id, mudanca) {
  progresso[id] = { ...progresso[id], ...mudanca };
  try {
    localStorage.setItem(CHAVE, JSON.stringify(progresso));
  } catch {
    // Navegação privada ou sem espaço: segue sem salvar
  }
}

/** Texto com trechos entre crases vira texto com <code>. */
function comCodigo(texto) {
  return texto.split('`').map((parte, i) => (i % 2 ? el('code', { texto: parte }) : parte));
}

function criarDesafio(ex, aoResolver) {
  const situacao = el('span', { classe: 'desafio-situacao' });
  const corpo = el('div', { classe: 'desafio-corpo' });
  const cartao = el(
    'details',
    { classe: 'card wide desafio', id: `desafio-${ex.id}` },
    el('summary', {}, el('span', { classe: 'tag desafio-tag', texto: 'desafio' }), el('span', { classe: 'desafio-titulo', texto: ex.titulo }), el('span', { classe: 'desafio-nivel', texto: ex.nivel }), situacao),
    el('div', { classe: 'logic-text' }, ...comCodigo(ex.enunciado)),
    corpo,
  );

  function marcar() {
    const resolvido = Boolean(progresso[ex.id]?.resolvido);
    cartao.classList.toggle('resolvido', resolvido);
    situacao.textContent = resolvido ? '✓ resolvido' : '';
  }

  function montar() {
    const resultado = el('div', { classe: 'saida', role: 'status' });
    const extra = el('div', { classe: 'desafio-extra', role: 'status' });
    resultado.hidden = true;

    const editor = criarEditor(progresso[ex.id]?.codigo ?? ex.inicial, {
      rotulo: `Sua resposta: ${ex.titulo}`,
      aoMudar: codigo => salvar(ex.id, { codigo }),
      aoRodar: () => conferir.click(),
    });

    const conferir = botao('Conferir', 'acao rodar', () =>
      ocupar(conferir, async () => {
        const resposta = await rodarPython(editor.codigo, ex.testes);
        mostrarTestes(resultado, resposta);
        if (resposta.passou) {
          salvar(ex.id, { resolvido: true });
          marcar();
          aoResolver();
        }
      }));

    const dica = botao('Dica', 'acao', () => {
      extra.replaceChildren(el('p', { classe: 'logic-text' }, ...comCodigo(ex.dica)));
    });
    const solucao = botao('Ver solução', 'acao', () => {
      const code = el('code', { classe: 'language-python', texto: ex.solucao });
      extra.replaceChildren(el('pre', { tabindex: '0' }, code));
      window.Prism?.highlightElement(code);
    });
    const recomecar = botao('Recomeçar', 'acao', () => {
      editor.codigo = ex.inicial;
      salvar(ex.id, { codigo: undefined });
      resultado.hidden = true;
      extra.replaceChildren();
      editor.area.focus();
    });

    corpo.append(editor.raiz, el('div', { classe: 'acoes' }, conferir, dica, solucao, recomecar), resultado, extra);
  }

  // São 16 editores: cada um só é montado quando o desafio abre
  cartao.addEventListener('toggle', () => {
    if (cartao.open && !corpo.hasChildNodes()) montar();
  });

  marcar();
  return cartao;
}

function atualizarPainel(exercicios) {
  const feitos = exercicios.filter(ex => progresso[ex.id]?.resolvido);
  const proximo = exercicios.find(ex => !progresso[ex.id]?.resolvido);
  const link = document.getElementById('progresso-proximo');

  document.getElementById('progresso-contagem').textContent = `${feitos.length} de ${exercicios.length} desafios resolvidos.`;
  document.getElementById('progresso-barra').style.width = `${(feitos.length / exercicios.length) * 100}%`;
  link.textContent = proximo ? `${feitos.length ? 'Próximo' : 'Começar'}: ${proximo.titulo}` : 'Você fechou todos.';
  if (proximo) link.href = `#desafio-${proximo.id}`;
  else link.removeAttribute('href');
  document.getElementById('progresso').hidden = false;

  for (const ex of feitos) {
    const item = document.querySelector(`nav a[href="#${ex.secao}"]`);
    if (!item || item.classList.contains('feito')) continue;
    item.classList.add('feito');
    item.append(el('span', { classe: 'sr-only', texto: ' (desafio resolvido)' }));
  }
}

function abrirPeloEndereco() {
  if (!location.hash.startsWith('#desafio-')) return;
  const cartao = document.getElementById(location.hash.slice(1));
  if (!cartao) return;
  cartao.open = true;
  cartao.scrollIntoView();
}

export async function initDesafios() {
  const resposta = await fetch('exercicios.json');
  if (!resposta.ok) throw new Error(`exercicios.json: HTTP ${resposta.status}`);
  const exercicios = await resposta.json();

  for (const ex of exercicios) {
    document.querySelector(`#${ex.secao} .cards`)?.append(criarDesafio(ex, () => atualizarPainel(exercicios)));
  }
  atualizarPainel(exercicios);

  window.addEventListener('hashchange', abrirPeloEndereco);
  // Clicar de novo no mesmo link não dispara hashchange
  document.getElementById('progresso-proximo').addEventListener('click', () => setTimeout(abrirPeloEndereco));
  abrirPeloEndereco();
}
