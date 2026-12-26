/** Cria um elemento. Texto entra sempre como texto, nunca como HTML. */
export function el(tag, { classe, texto, ...atributos } = {}, ...filhos) {
  const no = document.createElement(tag);
  if (classe) no.className = classe;
  if (texto != null) no.textContent = texto;
  for (const [nome, valor] of Object.entries(atributos)) no.setAttribute(nome, valor);
  no.append(...filhos);
  return no;
}

/** Texto com trechos entre crases vira texto com <code>. */
export function comCodigo(texto) {
  return texto.split('`').map((parte, i) => (i % 2 ? el('code', { texto: parte }) : parte));
}

export function botao(texto, classe, aoClicar) {
  const b = el('button', { type: 'button', classe, texto });
  b.addEventListener('click', aoClicar);
  return b;
}

/** Desabilita o botão e troca o rótulo enquanto `tarefa` não termina. */
export async function ocupar(b, tarefa) {
  const rotulo = b.textContent;
  b.disabled = true;
  b.textContent = 'Rodando…';
  // O primeiro uso baixa o Python; avisa se demorar
  const aviso = setTimeout(() => { b.textContent = 'Carregando Python…'; }, 700);
  try {
    return await tarefa();
  } finally {
    clearTimeout(aviso);
    b.disabled = false;
    b.textContent = rotulo;
  }
}
