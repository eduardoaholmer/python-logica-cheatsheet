// Deixa a cola funcionar offline depois da primeira visita, e o Python depois do
// primeiro "Rodar".
const CACHE = 'cola-v1'; // troque ao mudar a versão do Pyodide ou do Prism

const PRISM = 'https://cdnjs.cloudflare.com/ajax/libs/prism/1.29.0/';
const ARQUIVOS = [
  './',
  'style.css',
  'exercicios.json',
  'perguntas.json',
  'manifest.webmanifest',
  'assets/icone.svg',
  'python/motor.py',
  'aulas/arquivos.html',
  'aulas/classes.html',
  'aulas/condicionais.html',
  'aulas/dicts.html',
  'aulas/erros.html',
  'aulas/funcoes.html',
  'aulas/funcoes-avancadas.html',
  'aulas/listas.html',
  'aulas/loops.html',
  'aulas/modulos.html',
  'aulas/operadores.html',
  'aulas/padroes.html',
  'aulas/pegadinhas.html',
  'aulas/strings.html',
  'aulas/tuplas.html',
  'aulas/variaveis.html',
  'js/agenda.js',
  'js/aulas.js',
  'js/busca.js',
  'js/desafios.js',
  'js/editor.js',
  'js/elementos.js',
  'js/exemplos.js',
  'js/formulas.js',
  'js/main.js',
  'js/navegacao.js',
  'js/perguntas.js',
  'js/progresso.js',
  'js/python.js',
  'js/revisao.js',
  'js/saida.js',
  'js/tema.js',
  'js/worker.js',
  `${PRISM}prism.min.js`,
  `${PRISM}components/prism-python.min.js`,
];

// URLs com versão nunca mudam de conteúdo: dá para servir do cache sem perguntar
const IMUTAVEIS = ['cdn.jsdelivr.net', 'cdnjs.cloudflare.com', 'fonts.gstatic.com', 'fonts.googleapis.com'];

self.addEventListener('install', evento => {
  evento.waitUntil(caches.open(CACHE).then(cache => cache.addAll(ARQUIVOS)));
  self.skipWaiting();
});

self.addEventListener('activate', evento => {
  evento.waitUntil((async () => {
    const nomes = await caches.keys();
    await Promise.all(nomes.filter(n => n.startsWith('cola-') && n !== CACHE).map(n => caches.delete(n)));
    await self.clients.claim();
  })());
});

async function buscarEGuardar(pedido) {
  const resposta = await fetch(pedido);
  if (resposta.ok) {
    const cache = await caches.open(CACHE);
    await cache.put(pedido, resposta.clone());
  }
  return resposta;
}

self.addEventListener('fetch', evento => {
  const { request } = evento;
  if (request.method !== 'GET') return;
  const { origin, hostname } = new URL(request.url);

  if (IMUTAVEIS.includes(hostname)) {
    evento.respondWith(caches.match(request).then(guardada => guardada ?? buscarEGuardar(request)));
  } else if (origin === self.location.origin) {
    // Rede primeiro: quem está online vê sempre a versão publicada
    evento.respondWith(
      buscarEGuardar(request).catch(async () => (await caches.match(request)) ?? Response.error()),
    );
  }
});
