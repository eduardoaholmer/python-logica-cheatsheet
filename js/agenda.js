// Quando cada pergunta volta. Datas são texto 'AAAA-MM-DD' no fuso de quem usa:
// comparar como texto já dá a ordem certa, e horário de verão não atrapalha.
import { guardar, ler } from './progresso.js';

export const CHAVE = 'cola:revisao'; // { [id]: { etapa, proxima } }
export const INTERVALOS = [1, 3, 7, 16];

export function diaDe(data = new Date()) {
  const doisDigitos = n => String(n).padStart(2, '0');
  return `${data.getFullYear()}-${doisDigitos(data.getMonth() + 1)}-${doisDigitos(data.getDate())}`;
}

export function somarDias(dia, quantos) {
  const [ano, mes, d] = dia.split('-').map(Number);
  return diaDe(new Date(ano, mes - 1, d + quantos)); // o Date vira o mês e o ano sozinho
}

/**
 * Novo registro da pergunta depois de uma resposta.
 * Acertar no dia marcado (ou depois) avança; errar volta para o começo; acertar
 * antes da hora não muda nada. `proxima: null` = passou por todos os intervalos.
 */
export function agendar(registro, acertou, hoje) {
  if (!registro || !acertou) return { etapa: 0, proxima: somarDias(hoje, INTERVALOS[0]) };
  if (registro.proxima === null || registro.proxima > hoje) return registro;
  const etapa = registro.etapa + 1;
  return { etapa, proxima: etapa < INTERVALOS.length ? somarDias(hoje, INTERVALOS[etapa]) : null };
}

const registros = ler(CHAVE);

export const lerAgenda = () => registros;
export const jaRespondida = id => id in registros;

export function anotar(id, acertou) {
  registros[id] = agendar(registros[id], acertou, diaDe());
  guardar(CHAVE, registros);
  document.dispatchEvent(new CustomEvent('cola:revisao'));
}
