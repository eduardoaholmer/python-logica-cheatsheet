import { initAulas } from './aulas.js';
import { initSearch } from './busca.js';
import { initDesafios } from './desafios.js';
import { prepararBlocos } from './exemplos.js';
import { initFormulas } from './formulas.js';
import {
  initBackToTop,
  initKeyboardShortcuts,
  initNavActiveState,
  initNavScrollIndicator,
  initProgressBar,
  initSectionAnchors,
  updateHeaderHeight,
} from './navegacao.js';
import { initPerguntas } from './perguntas.js';
import { initRevisao } from './revisao.js';
import { initThemeToggle } from './tema.js';

updateHeaderHeight();
initThemeToggle();
initProgressBar();
initBackToTop();
initNavActiveState();
initNavScrollIndicator();
initKeyboardShortcuts();
initSectionAnchors();
prepararBlocos(document.querySelector('main'));
initAulas();
initFormulas();

// Uma de cada vez: a ordem aqui é a ordem dos cards no fim da seção
await initPerguntas().then(initRevisao).catch(erro => console.error('Perguntas indisponíveis:', erro));
await initDesafios().catch(erro => console.error('Desafios indisponíveis:', erro));
initSearch(); // indexa os cards uma vez só, então vem depois de todos entrarem na página

if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('sw.js').catch(erro => console.warn('Sem modo offline:', erro));
}
