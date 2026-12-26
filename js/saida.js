import { el } from './elementos.js';

export function blocoDeErro({ tipo, mensagem, linha, dica }) {
  const onde = linha ? ` (linha ${linha})` : '';
  const bloco = el('div', { classe: 'saida-erro' }, el('strong', { texto: tipo }), `${onde}: ${mensagem}`);
  if (dica) bloco.append(el('p', { texto: dica }));
  return bloco;
}

/** Mostra o que cada instrução produziu: print como texto, expressão como `código → valor`. */
export function mostrarSaida(destino, { passos, erro }) {
  destino.replaceChildren();
  for (const { codigo, impresso, valor } of passos) {
    if (impresso) destino.append(el('div', { classe: 'saida-texto', texto: impresso.replace(/\n$/, '') }));
    if (valor !== null) {
      destino.append(
        el('div', { classe: 'saida-valor' }, el('span', { texto: codigo }), ' → ', el('b', { texto: valor })),
      );
    }
  }
  if (erro) destino.append(blocoDeErro(erro));
  else if (!passos.length) destino.append(el('div', { classe: 'saida-vazia', texto: 'Rodou sem erro e não imprimiu nada.' }));
  destino.hidden = false;
}

/** Lista cada teste do desafio, com esperado e recebido quando não bate. */
export function mostrarTestes(destino, resultado) {
  if (resultado.erro) {
    mostrarSaida(destino, resultado);
    return;
  }
  const acertos = resultado.testes.filter(t => t.ok).length;
  const lista = el('ul', { classe: 'testes' });
  for (const { chamada, esperado, recebido, ok } of resultado.testes) {
    const item = el('li', { classe: ok ? 'ok' : 'falhou' }, el('span', { classe: 'sr-only', texto: ok ? 'Passou: ' : 'Falhou: ' }), el('code', { texto: chamada }));
    if (ok) item.append(' → ', el('code', { texto: recebido }));
    else item.append(el('div', {}, 'esperado ', el('code', { texto: esperado }), ', veio ', el('code', { texto: recebido })));
    lista.append(item);
  }
  const semReturn = resultado.testes.some(t => !t.ok && t.recebido === 'None');
  destino.replaceChildren(
    el('p', {
      classe: resultado.passou ? 'veredito ok' : 'veredito',
      texto: resultado.passou ? 'Resolvido!' : `${acertos} de ${resultado.testes.length} testes passaram.`,
    }),
    lista,
  );
  if (semReturn) destino.append(el('p', { classe: 'saida-vazia', texto: 'Veio None: a função terminou sem return?' }));
  destino.hidden = false;
}
