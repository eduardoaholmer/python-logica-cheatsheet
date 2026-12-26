// Cliente do worker: carrega o Python só no primeiro uso, executa um pedido por
// vez e corta o que passar do tempo.
const TEMPO_LIMITE = 5000;

let atual = null; // { worker, pronto }
let fila = Promise.resolve();

function iniciar() {
  const worker = new Worker(new URL('./worker.js', import.meta.url), { type: 'module' });
  const pronto = new Promise((resolve, reject) => {
    worker.addEventListener('message', ({ data }) => {
      if (data.tipo === 'pronto') resolve();
      if (data.tipo === 'falha') reject(new Error(data.mensagem));
    });
    worker.addEventListener('error', e => reject(new Error(e.message || 'worker não carregou')));
  });
  return { worker, pronto };
}

function descartar() {
  atual?.worker.terminate();
  atual = null;
}

const falha = (tipo, mensagem, dica) => ({
  passos: [],
  testes: [],
  passou: false,
  erro: { tipo, mensagem, dica, linha: null },
});

async function atender(codigo, testes) {
  atual ??= iniciar();
  try {
    await atual.pronto;
  } catch (erro) {
    console.error(erro);
    descartar();
    return falha('Sem Python', 'não consegui baixar o interpretador', 'Confira a internet e rode de novo.');
  }

  const { worker } = atual;
  return new Promise(resolve => {
    const relogio = setTimeout(() => {
      descartar();
      resolve(falha('Tempo esgotado', `passou de ${TEMPO_LIMITE / 1000} segundos`, 'Loop infinito? Confira se a condição do while chega a virar False.'));
    }, TEMPO_LIMITE);

    worker.addEventListener('message', function ouvir({ data }) {
      if (data.tipo !== 'resultado') return;
      worker.removeEventListener('message', ouvir);
      clearTimeout(relogio);
      resolve(data.resultado);
    });
    worker.postMessage({ codigo, testes });
  });
}

/** Executa `codigo`. Com `testes`, também confere cada um deles. */
export function rodarPython(codigo, testes = null) {
  const pedido = fila.then(() => atender(codigo, testes));
  fila = pedido.catch(() => {});
  return pedido;
}
