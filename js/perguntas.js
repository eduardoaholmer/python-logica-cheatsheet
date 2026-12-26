import { anotar, jaRespondida } from './agenda.js';
import { botao, comCodigo, el } from './elementos.js';
import { prepararBlocos } from './exemplos.js';

const LACUNA = '____';

export function embaralhar(itens) {
  const lista = [...itens];
  for (let i = lista.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [lista[i], lista[j]] = [lista[j], lista[i]];
  }
  return lista;
}

function blocoDeCodigo(codigo) {
  const code = el('code', { classe: 'language-python', texto: codigo });
  const pre = el('pre', { tabindex: '0' }, code);
  window.Prism?.highlightElement(code);
  return pre;
}

/**
 * Uma pergunta na tela. A resposta vale no primeiro clique, e só aí aparecem a
 * explicação e o botão de rodar o código.
 */
function criarPergunta(p, aoResponder) {
  const ehCodigo = p.tipo === 'aparece' || p.tipo === 'complete';
  const retorno = el('div', { classe: 'pergunta-retorno', role: 'status' });
  const codigo = el('div', { classe: 'pergunta-codigo' });
  if (p.codigo) codigo.append(blocoDeCodigo(p.codigo));

  const opcoes = embaralhar([p.certa, ...p.erradas]).map(opcao => {
    const b = botao('', 'opcao', () => responder(opcao.texto));
    b.append(el('span', {}, ...(ehCodigo ? [el('code', { texto: opcao.texto })] : comCodigo(opcao.texto))));
    return { ...opcao, botao: b };
  });

  let respondida = false;
  function responder(texto) {
    if (respondida) return;
    respondida = true;
    const acertou = texto === p.certa.texto;

    for (const o of opcoes) {
      // aria-disabled em vez de disabled: o foco do teclado continua onde está
      o.botao.setAttribute('aria-disabled', 'true');
      const marca = o.texto === p.certa.texto ? 'certa' : o.texto === texto ? 'errada' : null;
      if (!marca) continue;
      o.botao.classList.add(marca);
      o.botao.append(el('span', { classe: 'sr-only', texto: marca === 'certa' ? ' (resposta certa)' : ' (sua resposta)' }));
    }

    retorno.append(el('p', { classe: acertou ? 'veredito ok' : 'veredito', texto: acertou ? 'Certo!' : 'Ainda não.' }));
    if (!acertou) retorno.append(el('p', {}, ...comCodigo(opcoes.find(o => o.texto === texto).porque)));
    retorno.append(el('p', {}, ...comCodigo(p.certa.porque)));
    if (!acertou) retorno.append(el('p', {}, el('a', { href: `#${p.aula}`, texto: 'Ver este trecho na aula' })));

    if (p.codigo) {
      codigo.replaceChildren(blocoDeCodigo(p.codigo.replace(LACUNA, p.certa.texto)));
      prepararBlocos(codigo);
    }
    aoResponder(acertou);
  }

  return el(
    'div',
    { classe: 'pergunta', 'data-id': p.id, role: 'group', 'aria-label': p.enunciado.replaceAll('`', '') },
    el('p', { classe: 'pergunta-enunciado' }, ...comCodigo(p.enunciado)),
    codigo,
    ...(p.mostra ? [el('p', { classe: 'pergunta-mostra' }, 'Deve aparecer: ', el('code', { texto: p.mostra }))] : []),
    el('div', { classe: 'opcoes' }, ...opcoes.map(o => o.botao)),
    retorno,
  );
}

/** Mostra as perguntas uma por vez dentro de `destino` e chama `aoTerminar` no fim. */
export function mostrarSequencia(destino, perguntas, aoTerminar, posicao = 0) {
  const mostrar = (i, focar) => {
    const ultima = i === perguntas.length - 1;
    const passo = el('p', { classe: 'pergunta-posicao', tabindex: '-1', texto: `Pergunta ${i + 1} de ${perguntas.length}` });
    const tela = criarPergunta(perguntas[i], acertou => {
      anotar(perguntas[i].id, acertou);
      const seguir = botao(ultima ? 'Terminar' : 'Próxima pergunta', 'acao seguir', () => {
        if (ultima) aoTerminar();
        else mostrar(i + 1, true);
      });
      tela.append(el('div', { classe: 'acoes' }, seguir));
    });
    destino.replaceChildren(passo, tela);
    if (focar) passo.focus();
  };
  mostrar(posicao, false);
}

function criarCartao(perguntas) {
  const situacao = el('span', { classe: 'desafio-situacao' });
  const corpo = el('div', { classe: 'desafio-corpo' });
  const cartao = el(
    'details',
    { classe: 'card wide desafio perguntas' },
    el('summary', {}, el('span', { classe: 'tag py', texto: 'perguntas' }), el('span', { classe: 'desafio-titulo', texto: 'Responda de cabeça, antes de rodar' }), el('span', { classe: 'desafio-nivel', texto: `${perguntas.length} perguntas` }), situacao),
    corpo,
  );

  function marcar() {
    const feitas = perguntas.filter(p => jaRespondida(p.id)).length;
    situacao.textContent = feitas === perguntas.length ? '✓ respondidas' : feitas ? `${feitas} de ${perguntas.length}` : '';
  }

  function comecar(posicao) {
    mostrarSequencia(corpo, perguntas, terminar, posicao);
  }

  function terminar() {
    const fim = el('p', { tabindex: '-1', texto: 'Você respondeu todas desta seção. Elas voltam na revisão, no topo da página, para você não esquecer.' });
    const refazer = botao('Responder de novo', 'acao', () => {
      comecar(0);
      corpo.firstChild.focus();
    });
    corpo.replaceChildren(fim, el('div', { classe: 'acoes' }, refazer));
    fim.focus();
  }

  cartao.addEventListener('toggle', () => {
    if (!cartao.open || corpo.hasChildNodes()) return;
    comecar(Math.max(0, perguntas.findIndex(p => !jaRespondida(p.id))));
  });
  document.addEventListener('cola:revisao', marcar);
  marcar();
  return cartao;
}

/** Põe as perguntas no fim de cada seção e devolve todas, para a revisão usar. */
export async function initPerguntas() {
  const resposta = await fetch('perguntas.json');
  if (!resposta.ok) throw new Error(`perguntas.json: HTTP ${resposta.status}`);
  const perguntas = await resposta.json();

  for (const secao of new Set(perguntas.map(p => p.secao))) {
    document.querySelector(`#${secao} .cards`)?.append(criarCartao(perguntas.filter(p => p.secao === secao)));
  }
  return perguntas;
}
