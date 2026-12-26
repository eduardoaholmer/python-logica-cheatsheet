import { botao, el } from './elementos.js';
import { prepararBlocos } from './exemplos.js';

const aulas = new Map(); // id da seção → { abrir, fechar }

async function carregar(secao) {
  const resposta = await fetch(`aulas/${secao}.html`);
  if (!resposta.ok) throw new Error(`aulas/${secao}.html: HTTP ${resposta.status}`);
  const modelo = document.createElement('template');
  modelo.innerHTML = await resposta.text(); // arquivo do próprio site, não texto de usuário
  return modelo.content;
}

function criarAula(section) {
  const secao = section.id;
  const titulo = section.querySelector('h2');
  const nome = document.querySelector(`nav a[href="#${secao}"]`).lastChild.textContent;
  const painel = el('div', { classe: 'aula', id: `aula-${secao}`, role: 'region', 'aria-label': `Aula: ${nome}` });
  painel.hidden = true;
  let carregada = false;

  const alternar = botao('Está com dúvida?', 'acao aula-abrir', () => (painel.hidden ? abrir() : fechar()));
  alternar.setAttribute('aria-expanded', 'false');
  alternar.setAttribute('aria-controls', painel.id);

  async function abrir() {
    painel.hidden = false;
    alternar.textContent = 'Fechar aula';
    alternar.setAttribute('aria-expanded', 'true');
    if (carregada) return;
    carregada = true;
    try {
      const conteudo = await carregar(secao);
      const encerrar = botao('Fechar aula', 'acao', () => {
        fechar();
        alternar.focus();
        section.scrollIntoView();
      });
      painel.replaceChildren(conteudo, encerrar);
      window.Prism?.highlightAllUnder(painel);
      prepararBlocos(painel);
    } catch (erro) {
      console.error(erro);
      carregada = false;
      painel.replaceChildren(el('p', { texto: 'Não consegui abrir a aula. Confira a internet, feche e abra de novo.' }));
    }
  }

  function fechar() {
    painel.hidden = true;
    alternar.textContent = 'Está com dúvida?';
    alternar.setAttribute('aria-expanded', 'false');
  }

  const cabecalho = el('div', { classe: 'secao-topo' });
  titulo.replaceWith(cabecalho);
  cabecalho.append(titulo, alternar);
  cabecalho.after(painel);
  aulas.set(secao, abrir);
}

/** `#aula-loops-range` abre a aula de Loops já no trecho sobre range. */
async function abrirPeloEndereco() {
  const alvo = location.hash.slice(1);
  if (!alvo.startsWith('aula-')) return;
  const secao = [...aulas.keys()].find(id => alvo === `aula-${id}` || alvo.startsWith(`aula-${id}-`));
  if (!secao) return;
  await aulas.get(secao)();
  const trecho = document.getElementById(alvo);
  if (!trecho) return;
  trecho.tabIndex = -1;
  trecho.focus({ preventScroll: true });
  trecho.scrollIntoView();
}

/** Põe "Está com dúvida?" em cada seção marcada com data-aula. */
export function initAulas() {
  document.querySelectorAll('section[data-aula]').forEach(criarAula);
  window.addEventListener('hashchange', abrirPeloEndereco);
  // Clicar de novo no mesmo link não dispara hashchange
  document.addEventListener('click', e => {
    const link = e.target.closest('a[href^="#aula-"]');
    if (link && link.hash === location.hash) abrirPeloEndereco();
  });
  abrirPeloEndereco();
}
