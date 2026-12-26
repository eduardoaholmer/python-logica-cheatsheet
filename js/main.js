import { initAulas } from './aulas.js';
import { initSearch } from './busca.js';
import { initDesafios } from './desafios.js';
import { prepararBlocos } from './exemplos.js';
import {
  initBackToTop,
  initKeyboardShortcuts,
  initNavActiveState,
  initNavScrollIndicator,
  initProgressBar,
  initSectionAnchors,
  updateHeaderHeight,
} from './navegacao.js';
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

// A busca indexa os cards uma vez só, então espera os desafios entrarem na página
initDesafios()
  .catch(erro => console.error('Desafios indisponíveis:', erro))
  .finally(initSearch);

if ('serviceWorker' in navigator) {
  navigator.serviceWorker.register('sw.js').catch(erro => console.warn('Sem modo offline:', erro));
}
