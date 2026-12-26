// Tudo que a pessoa fez fica no navegador dela, em chaves "cola:...".

export function ler(chave) {
  try {
    return JSON.parse(localStorage.getItem(chave)) ?? {};
  } catch {
    return {};
  }
}

export function guardar(chave, dados) {
  try {
    localStorage.setItem(chave, JSON.stringify(dados));
  } catch {
    // Navegação privada ou sem espaço: segue sem salvar
  }
}
