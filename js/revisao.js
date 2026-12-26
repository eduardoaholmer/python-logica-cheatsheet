import { CHAVE as CHAVE_REVISAO, INTERVALOS, diaDe, lerAgenda, somarDias } from './agenda.js';
import { CHAVE as CHAVE_DESAFIOS } from './desafios.js';
import { botao, el } from './elementos.js';
import { embaralhar, mostrarSequencia } from './perguntas.js';
import { guardar, ler } from './progresso.js';

const AVISO = 'cola:aviso'; // sobrevive ao recarregar depois de importar

const quantas = n => `${n} ${n === 1 ? 'pergunta' : 'perguntas'}`;

function porExtenso(dia) {
  if (dia === somarDias(diaDe(), 1)) return 'amanhã';
  const [ano, mes, d] = dia.split('-').map(Number);
  return `em ${new Date(ano, mes - 1, d).toLocaleDateString('pt-BR', { day: 'numeric', month: 'long' })}`;
}

/** Separa o que é para hoje (ou ficou de outro dia) e quando é a próxima leva. */
export function resumir(registros, ids, hoje) {
  const marcadas = ids.filter(id => registros[id]?.proxima);
  const proxima = marcadas.map(id => registros[id].proxima).filter(dia => dia > hoje).sort()[0] ?? null;
  return {
    hoje: marcadas.filter(id => registros[id].proxima <= hoje),
    proxima,
    naProxima: marcadas.filter(id => registros[id].proxima === proxima).length,
    comecou: ids.some(id => registros[id]),
  };
}

const ehObjeto = x => typeof x === 'object' && x !== null && !Array.isArray(x);

/** Fica só com o que tem o formato esperado: o arquivo pode ter sido editado à mão. */
export function limparImportado(dados) {
  if (!ehObjeto(dados) || dados.app !== 'cola-python') throw new Error('não é um arquivo de progresso da cola');
  const filtrar = (grupo, valido) =>
    Object.fromEntries(Object.entries(ehObjeto(grupo) ? grupo : {}).filter(([, v]) => ehObjeto(v) && valido(v)));
  return {
    desafios: filtrar(dados.desafios, v =>
      ['string', 'undefined'].includes(typeof v.codigo) && ['boolean', 'undefined'].includes(typeof v.resolvido)),
    revisao: filtrar(dados.revisao, v =>
      Number.isInteger(v.etapa) && v.etapa >= 0 && v.etapa <= INTERVALOS.length
      && (v.proxima === null || /^\d{4}-\d{2}-\d{2}$/.test(v.proxima))),
  };
}

function exportar() {
  const dados = { app: 'cola-python', desafios: ler(CHAVE_DESAFIOS), revisao: ler(CHAVE_REVISAO) };
  const endereco = URL.createObjectURL(new Blob([JSON.stringify(dados, null, 2)], { type: 'application/json' }));
  el('a', { href: endereco, download: `progresso-cola-python-${diaDe()}.json` }).click();
  setTimeout(() => URL.revokeObjectURL(endereco), 1000);
}

async function importar(arquivo, avisar) {
  let novo;
  try {
    novo = limparImportado(JSON.parse(await arquivo.text()));
  } catch (erro) {
    console.warn(erro);
    avisar('Esse arquivo não parece um progresso exportado daqui. Nada foi mudado.');
    return;
  }
  // Soma ao que já existe: o arquivo atualiza, mas não apaga nem "desresolve" nada
  const desafios = ler(CHAVE_DESAFIOS);
  for (const [id, d] of Object.entries(novo.desafios)) {
    desafios[id] = { ...desafios[id], ...d, resolvido: Boolean(desafios[id]?.resolvido || d.resolvido) };
  }
  guardar(CHAVE_DESAFIOS, desafios);
  guardar(CHAVE_REVISAO, { ...ler(CHAVE_REVISAO), ...novo.revisao });
  sessionStorage.setItem(AVISO, 'Progresso importado.');
  location.reload();
}

export function initRevisao(perguntas) {
  const raiz = document.getElementById('revisao');
  const porId = new Map(perguntas.map(p => [p.id, p]));
  const texto = el('p', { classe: 'revisao-texto', role: 'status' });
  const comecar = botao('Começar', 'acao rodar', abrir);
  const sessao = el('div', { classe: 'card revisao-sessao' });
  const aviso = el('p', { classe: 'revisao-aviso', role: 'status' });
  const arquivo = el('input', { type: 'file', accept: '.json,application/json', 'aria-label': 'Arquivo de progresso' });
  sessao.hidden = true;
  arquivo.hidden = true;
  arquivo.addEventListener('change', () => {
    if (arquivo.files[0]) importar(arquivo.files[0], mensagem => { aviso.textContent = mensagem; });
    arquivo.value = ''; // permite escolher o mesmo arquivo de novo
  });

  function atualizar() {
    const { hoje, proxima, naProxima, comecou } = resumir(lerAgenda(), [...porId.keys()], diaDe());
    comecar.hidden = !hoje.length || !sessao.hidden;
    if (hoje.length) texto.replaceChildren(el('strong', { texto: `Revisar hoje: ${quantas(hoje.length)}` }));
    else if (proxima) texto.textContent = `Nada para revisar hoje. ${naProxima === 1 ? 'Volta' : 'Voltam'} ${quantas(naProxima)} ${porExtenso(proxima)}.`;
    else if (comecou) texto.textContent = 'Você passou por todas as revisões das perguntas que respondeu.';
    else texto.textContent = 'Responda às perguntas de uma seção e elas voltam aqui nos dias seguintes, para você não esquecer.';
  }

  function abrir() {
    const { hoje } = resumir(lerAgenda(), [...porId.keys()], diaDe());
    sessao.hidden = false;
    mostrarSequencia(sessao, embaralhar(hoje).map(id => porId.get(id)), () => {
      sessao.hidden = true;
      sessao.replaceChildren();
      atualizar();
      texto.tabIndex = -1;
      texto.focus();
    });
    sessao.firstChild.focus();
    atualizar();
  }

  raiz.append(
    el('div', { classe: 'revisao-linha' }, texto, comecar),
    sessao,
    el(
      'details',
      { classe: 'revisao-dados' },
      el('summary', { texto: 'Guardar ou trazer meu progresso' }),
      el('p', { texto: 'Seu progresso fica só neste navegador. Exporte um arquivo para não perder ou para continuar em outro aparelho.' }),
      el('div', { classe: 'acoes' }, botao('Exportar', 'acao', exportar), botao('Importar', 'acao', () => arquivo.click()), arquivo),
    ),
    aviso,
  );
  aviso.textContent = sessionStorage.getItem(AVISO) ?? '';
  sessionStorage.removeItem(AVISO);

  document.addEventListener('cola:revisao', atualizar);
  document.addEventListener('visibilitychange', atualizar); // aba aberta de um dia para o outro
  atualizar();
  raiz.hidden = false;
}
