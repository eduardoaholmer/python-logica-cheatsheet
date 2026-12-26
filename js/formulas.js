import { botao, el } from './elementos.js';
import { rodarPython } from './python.js';
import { mostrarSaida } from './saida.js';

/*
 * Cada fórmula: campos que a pessoa muda, o código que eles formam e o desenho do
 * resultado. O resultado vem sempre do Python; aqui só se decide como mostrar.
 */
const FORMULAS = [
  {
    secao: 'loops',
    titulo: 'range(início, fim, passo)',
    texto: 'Mude os números e veja por onde o range passa. Repare no fim: ele nunca entra.',
    campos: [
      { nome: 'inicio', rotulo: 'início', valor: 1, min: -10, max: 20 },
      { nome: 'fim', rotulo: 'fim', valor: 10, min: -10, max: 20 },
      { nome: 'passo', rotulo: 'passo', valor: 2, min: -10, max: 10 },
    ],
    exemplos: [
      { rotulo: 'De 0 a 4', valores: { inicio: 0, fim: 5, passo: 1 } },
      { rotulo: 'De trás para frente', valores: { inicio: 10, fim: 0, passo: -1 } },
      { rotulo: 'Contra a mão', valores: { inicio: 10, fim: 0, passo: 1 } },
      { rotulo: 'Passo zero', valores: { inicio: 0, fim: 5, passo: 0 } },
    ],
    codigo: v => `list(range(${v.inicio}, ${v.fim}, ${v.passo}))`,
    desenhar(valor, v) {
      const gerados = JSON.parse(valor);
      const regua = el('div', { classe: 'regua', 'aria-hidden': 'true' });
      const [menor, maior] = [Math.min(v.inicio, v.fim), Math.max(v.inicio, v.fim)];
      for (let n = menor; n <= maior; n++) {
        const casa = el('span', { texto: n });
        if (gerados.includes(n)) casa.className = 'dentro';
        if (n === v.fim) {
          casa.className = 'fim';
          casa.append(el('small', { texto: 'fim' }));
        }
        regua.append(casa);
      }
      const nota = gerados.length
        ? `${gerados.length} ${gerados.length === 1 ? 'número, uma volta' : `números, ${gerados.length} voltas`} no for.`
        : 'Lista vazia: o passo precisa andar do início em direção ao fim. Um for aqui não daria nenhuma volta.';
      return [regua, el('p', { classe: 'formula-nota', texto: nota })];
    },
  },
];

function criarFormula(f) {
  const code = el('code', { classe: 'language-python' });
  const resultado = el('div', { classe: 'formula-resultado', role: 'status' });
  const entradas = {};
  const campos = f.campos.map(({ nome, rotulo, valor, min, max }) => {
    const entrada = el('input', { type: 'number', value: valor, min, max, step: 1, required: '' });
    entrada.addEventListener('input', agendarCalculo);
    entradas[nome] = entrada;
    return el('label', {}, el('span', { texto: rotulo }), entrada);
  });

  const valores = () => Object.fromEntries(f.campos.map(c => [c.nome, entradas[c.nome].valueAsNumber]));

  function pintar() {
    code.textContent = f.codigo(valores());
    window.Prism?.highlightElement(code);
  }

  let pedido = 0;
  let espera;

  function agendarCalculo() {
    clearTimeout(espera);
    pedido++; // o que estiver a caminho já não vale
    const fora = f.campos.find(c => !entradas[c.nome].checkValidity());
    if (fora) {
      resultado.replaceChildren(el('p', { classe: 'formula-nota', texto: `Em ${fora.rotulo}, use um número inteiro de ${fora.min} a ${fora.max}.` }));
      return;
    }
    pintar();
    espera = setTimeout(calcular, 120);
  }

  async function calcular() {
    const meu = ++pedido;
    const v = valores();
    const aviso = setTimeout(() => {
      if (meu === pedido) resultado.replaceChildren(el('p', { classe: 'formula-nota', texto: 'Carregando Python…' }));
    }, 700);
    const resposta = await rodarPython(f.codigo(v));
    clearTimeout(aviso);
    if (meu !== pedido) return; // a pessoa já mudou de novo

    if (resposta.erro) {
      const saida = el('div', { classe: 'saida' });
      mostrarSaida(saida, resposta);
      resultado.replaceChildren(saida);
      return;
    }
    const { valor } = resposta.passos.at(-1);
    resultado.replaceChildren(el('p', { classe: 'formula-valor' }, '→ ', el('b', { texto: valor })), ...f.desenhar(valor, v));
  }

  const exemplos = f.exemplos.map(({ rotulo, valores: novos }) =>
    botao(rotulo, 'acao', () => {
      for (const [nome, valor] of Object.entries(novos)) entradas[nome].value = valor;
      pintar();
      clearTimeout(espera);
      calcular();
    }));

  pintar();
  return el(
    'div',
    { classe: 'card wide formula' },
    el('div', { classe: 'tag py', texto: f.titulo }),
    el('div', { classe: 'logic-text', texto: f.texto }),
    el('div', { classe: 'formula-campos' }, ...campos),
    el('pre', { classe: 'formula-codigo', tabindex: '0' }, code),
    el('div', { classe: 'acoes' }, botao('Rodar', 'acao rodar', calcular), ...exemplos),
    resultado,
  );
}

export function initFormulas() {
  for (const f of FORMULAS) document.querySelector(`#${f.secao} .cards`)?.append(criarFormula(f));
}
