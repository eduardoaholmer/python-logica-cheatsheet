import { botao, el } from './elementos.js';
import { rodarPython } from './python.js';
import { blocoDeErro } from './saida.js';

/*
 * Cada fórmula tem os campos que a pessoa muda, o código que eles formam e o desenho
 * do resultado. O resultado vem sempre do Python: aqui só se decide como mostrar.
 *
 * `codigo` é o que aparece na tela. `apoio`, quando existe, roda logo depois e imprime
 * em JSON o que o desenho precisa saber e o código da tela não mostra.
 */
const LETRAS = 'chocolate';

const FORMULAS = [
  {
    secao: 'operadores',
    titulo: 'and, or e not',
    texto: 'Ligue e desligue cada valor. A linha da tabela que acende é a combinação de agora.',
    campos: [
      { tipo: 'liga', nome: 'a', rotulo: 'a é verdadeiro', valor: true },
      { tipo: 'liga', nome: 'b', rotulo: 'b é verdadeiro', valor: false },
    ],
    codigo: v => `a = ${py(v.a)}\nb = ${py(v.b)}\n\na and b\na or b\nnot a`,
    apoio: () => 'import json\nprint(json.dumps([[x, y, x and y, x or y, not x] for x in (True, False) for y in (True, False)]))',
    desenhar({ dados }, v) {
      const linhas = dados.map(([a, b, ...resultados]) => {
        const linha = el('tr', {}, ...[a, b, ...resultados].map(x => el('td', { classe: x ? 'sim' : 'nao', texto: py(x) })));
        if (a === v.a && b === v.b) {
          linha.className = 'atual';
          linha.setAttribute('aria-current', 'true');
        }
        return linha;
      });
      const topo = el('tr', {}, ...['a', 'b', 'a and b', 'a or b', 'not a'].map(texto => el('th', { texto })));
      return [el('table', { classe: 'formula-tabela' }, topo, ...linhas)];
    },
  },
  {
    secao: 'condicionais',
    titulo: 'if / elif / else',
    texto: 'Arraste a nota e veja até onde o Python lê. Depois do primeiro verdadeiro, ele não testa mais nada.',
    campos: [{ tipo: 'faixa', nome: 'nota', rotulo: 'nota', valor: 7, min: 0, max: 10, passo: 0.5 }],
    codigo: v => `nota = ${v.nota}\nif nota >= 9:\n    print("excelente")\nelif nota >= 6:\n    print("aprovado")\nelse:\n    print("reprovado")`,
    desenhar({ passos }) {
      const escolhido = ['excelente', 'aprovado', 'reprovado'].indexOf(passos[0].impresso.trim());
      const caminho = ['if nota >= 9', 'elif nota >= 6', 'else'].map((teste, i) => {
        const situacao = i < escolhido ? 'deu False, segue' : i === escolhido ? 'este bloco roda' : 'nem foi lido';
        return el('li', { classe: ['passou', 'rodou', 'ignorado'][Math.sign(i - escolhido) + 1] }, el('code', { texto: teste }), el('span', { texto: situacao }));
      });
      return [el('ol', { classe: 'formula-caminho' }, ...caminho)];
    },
  },
  {
    secao: 'loops',
    titulo: 'range(início, fim, passo)',
    texto: 'Mude os números e veja por onde o range passa. Repare no fim: ele nunca entra.',
    campos: [
      { tipo: 'numero', nome: 'inicio', rotulo: 'início', valor: 1, min: -10, max: 20 },
      { tipo: 'numero', nome: 'fim', rotulo: 'fim', valor: 10, min: -10, max: 20 },
      { tipo: 'numero', nome: 'passo', rotulo: 'passo', valor: 2, min: -10, max: 10 },
    ],
    exemplos: [
      { rotulo: 'De 0 a 4', valores: { inicio: 0, fim: 5, passo: 1 } },
      { rotulo: 'De trás para frente', valores: { inicio: 10, fim: 0, passo: -1 } },
      { rotulo: 'Contra a mão', valores: { inicio: 10, fim: 0, passo: 1 } },
      { rotulo: 'Passo zero', valores: { inicio: 0, fim: 5, passo: 0 } },
    ],
    codigo: v => `list(range(${v.inicio}, ${v.fim}, ${v.passo}))`,
    desenhar({ passos }, v) {
      const gerados = JSON.parse(passos[0].valor);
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
  {
    secao: 'strings',
    titulo: 's[início:fim:passo]',
    texto: 'Mude a fatia e veja quais letras entram. Deixe um campo vazio para usar a ponta do texto.',
    campos: [
      { tipo: 'numero', nome: 'inicio', rotulo: 'início', valor: 0, min: -12, max: 12, opcional: true },
      { tipo: 'numero', nome: 'fim', rotulo: 'fim', valor: 4, min: -12, max: 12, opcional: true },
      { tipo: 'numero', nome: 'passo', rotulo: 'passo', valor: '', min: -5, max: 5, opcional: true },
    ],
    exemplos: [
      { rotulo: 'As 3 últimas', valores: { inicio: -3, fim: '', passo: '' } },
      { rotulo: 'Uma sim, uma não', valores: { inicio: '', fim: '', passo: 2 } },
      { rotulo: 'Ao contrário', valores: { inicio: '', fim: '', passo: -1 } },
      { rotulo: 'Além do fim', valores: { inicio: 5, fim: 12, passo: '' } },
    ],
    codigo: v => `s = "${LETRAS}"\ns[${fatia(v)}]`,
    apoio: v => `import json\nprint(json.dumps(list(range(len(s)))[${fatia(v)}]))`,
    desenhar({ dados }) {
      const casas = [...LETRAS].map((letra, i) =>
        el('span', { classe: dados.includes(i) ? 'dentro' : '' }, letra, el('small', { texto: i }), el('small', { texto: i - LETRAS.length })));
      return [
        el('div', { classe: 'regua letras', 'aria-hidden': 'true' }, ...casas),
        el('p', { classe: 'formula-nota', texto: 'Embaixo de cada letra: o índice contando do começo e o índice contando do fim.' }),
      ];
    },
  },
  {
    secao: 'funcoes-avancadas',
    titulo: '[expressão for n in lista if condição]',
    texto: 'Troque o que fazer com cada número e quem pode passar.',
    campos: [
      { tipo: 'escolha', nome: 'expressao', rotulo: 'expressão', valor: 'n * 2', opcoes: ['n * 2', 'n ** 2', 'n + 100', 'str(n)', 'n'] },
      { tipo: 'escolha', nome: 'condicao', rotulo: 'condição', valor: 'n % 2 == 0', opcoes: ['n % 2 == 0', 'n % 2 != 0', 'n > 3', 'n > 10', 'True'] },
    ],
    codigo: v => `nums = [1, 2, 3, 4, 5, 6]\n[${v.expressao} for n in nums if ${v.condicao}]`,
    apoio: v => `import json\nprint(json.dumps([[n, bool(${v.condicao}), repr(${v.expressao})] for n in nums]))`,
    desenhar({ dados }) {
      const linhas = dados.map(([n, passa, resultado]) =>
        el('li', { classe: passa ? 'rodou' : 'ignorado' }, el('code', { texto: n }), el('span', { texto: passa ? 'passa e vira' : 'barrado' }), ...(passa ? [el('code', { texto: resultado })] : [])));
      return [el('ul', { classe: 'formula-caminho' }, ...linhas)];
    },
  },
  {
    secao: 'pegadinhas',
    titulo: 'b = a ou b = a.copy()',
    texto: 'Acrescente itens em b e veja se a muda junto.',
    campos: [
      { tipo: 'escolha', nome: 'copia', rotulo: 'como criar b', valor: 'b = a', opcoes: ['b = a', 'b = a.copy()'] },
      { tipo: 'numero', nome: 'novos', rotulo: 'itens novos em b', valor: 1, min: 0, max: 5 },
    ],
    codigo: v => ['a = [1, 2]', v.copia, ...Array.from({ length: v.novos }, (_, i) => `b.append(${i + 3})`), 'a', 'b'].join('\n'),
    apoio: () => 'import json\nprint(json.dumps({"mesma": a is b, "a": a, "b": b}))',
    desenhar({ dados }) {
      const lista = (nomes, itens) =>
        el('div', { classe: 'lista-na-memoria' }, el('strong', { texto: nomes }), el('span', { 'aria-hidden': 'true', texto: '→' }), el('div', { classe: 'regua' }, ...itens.map(n => el('span', { classe: 'dentro', texto: n }))));
      return dados.mesma
        ? [lista('a e b', dados.a), el('p', { classe: 'formula-nota', texto: 'Uma lista só, com dois nomes. O que muda por um aparece no outro.' })]
        : [lista('a', dados.a), lista('b', dados.b), el('p', { classe: 'formula-nota', texto: 'Duas listas separadas. O append em b não chega em a.' })];
    },
  },
];

const py = valor => (valor ? 'True' : 'False');

function fatia({ inicio, fim, passo }) {
  const partes = [inicio, fim, passo].map(n => (Number.isNaN(n) ? '' : n));
  return partes[2] === '' ? partes.slice(0, 2).join(':') : partes.join(':');
}

/** Um campo na tela: o elemento, como ler e como trocar o valor. */
function criarCampo(campo, aoMudar) {
  const { tipo, rotulo, valor, min, max } = campo;

  if (tipo === 'escolha') {
    const lista = el('select', {}, ...campo.opcoes.map(o => el('option', { texto: o })));
    lista.value = valor;
    lista.addEventListener('change', aoMudar);
    return { raiz: el('label', {}, el('span', { texto: rotulo }), lista), entrada: lista, ler: () => lista.value };
  }

  if (tipo === 'liga') {
    const caixa = el('input', { type: 'checkbox' });
    caixa.checked = valor;
    caixa.addEventListener('change', aoMudar);
    return { raiz: el('label', { classe: 'campo-liga' }, caixa, el('span', { texto: rotulo })), entrada: caixa, ler: () => caixa.checked };
  }

  const entrada = el('input', { type: tipo === 'faixa' ? 'range' : 'number', min, max, step: campo.passo ?? 1, value: valor });
  entrada.required = tipo === 'numero' && !campo.opcional;
  entrada.addEventListener('input', aoMudar);
  const raiz = el('label', { classe: tipo === 'faixa' ? 'campo-faixa' : '' }, el('span', { texto: rotulo }), entrada);
  if (tipo === 'faixa') {
    const atual = el('output', { texto: valor });
    entrada.addEventListener('input', () => { atual.textContent = entrada.value; });
    raiz.append(atual);
  }
  return { raiz, entrada, ler: () => entrada.valueAsNumber };
}

function criarFormula(f) {
  const code = el('code', { classe: 'language-python' });
  const resultado = el('div', { classe: 'formula-resultado', role: 'status' });
  const campos = Object.fromEntries(f.campos.map(c => [c.nome, criarCampo(c, agendarCalculo)]));
  const valores = () => Object.fromEntries(Object.entries(campos).map(([nome, c]) => [nome, c.ler()]));
  const avisar = texto => resultado.replaceChildren(el('p', { classe: 'formula-nota', texto }));

  function pintar() {
    code.textContent = f.codigo(valores());
    window.Prism?.highlightElement(code);
  }

  let pedido = 0;
  let espera;

  function agendarCalculo() {
    clearTimeout(espera);
    pedido++; // o que estiver a caminho já não vale
    const fora = f.campos.find(c => !campos[c.nome].entrada.checkValidity());
    if (fora) {
      avisar(`Em ${fora.rotulo}, use um número inteiro de ${fora.min} a ${fora.max}.`);
      return;
    }
    pintar();
    espera = setTimeout(calcular, 120);
  }

  async function calcular() {
    if (f.campos.some(c => !campos[c.nome].entrada.checkValidity())) return;
    const meu = ++pedido;
    const v = valores();
    const aviso = setTimeout(() => {
      if (meu === pedido) avisar('Carregando Python…');
    }, 700);
    const apoio = f.apoio?.(v);
    const { passos, erro } = await rodarPython(f.codigo(v) + (apoio ? `\n${apoio}` : ''));
    clearTimeout(aviso);
    if (meu !== pedido) return; // a pessoa já mudou de novo

    if (erro) {
      resultado.replaceChildren(el('div', { classe: 'saida' }, blocoDeErro(erro)));
      return;
    }
    const dados = apoio ? JSON.parse(passos.pop().impresso) : null;
    const linhas = passos.map(p =>
      p.valor === null
        ? el('p', { classe: 'formula-valor' }, 'mostra ', el('b', { texto: p.impresso.trim() }))
        : el('p', { classe: 'formula-valor' }, `${p.codigo} → `, el('b', { texto: p.valor })));
    resultado.replaceChildren(...linhas, ...f.desenhar({ passos, dados }, v));
  }

  const exemplos = (f.exemplos ?? []).map(({ rotulo, valores: novos }) =>
    botao(rotulo, 'acao', () => {
      for (const [nome, valor] of Object.entries(novos)) campos[nome].entrada.value = valor;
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
    el('div', { classe: 'formula-campos' }, ...Object.values(campos).map(c => c.raiz)),
    el('pre', { classe: 'formula-codigo', tabindex: '0' }, code),
    el('div', { classe: 'acoes' }, botao('Rodar', 'acao rodar', calcular), ...exemplos),
    resultado,
  );
}

export function initFormulas() {
  for (const f of FORMULAS) document.querySelector(`#${f.secao} .cards`)?.append(criarFormula(f));
}
