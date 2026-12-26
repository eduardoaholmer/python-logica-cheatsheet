"""Executa código Python e devolve o que cada instrução produziu.

O mesmo arquivo roda em dois lugares: no navegador, dentro do Pyodide, quando
alguém clica em "Rodar"; e no CI, onde os testes conferem se o resultado escrito
nos comentários da cola é o que o Python realmente devolve.
"""

import ast
import contextlib
import io
import traceback

ARQUIVO = "<cola>"
LIMITE_SAIDA = 20_000

DICAS = {
    "SyntaxError": "O Python não entendeu a linha. Confira dois-pontos, aspas e parênteses.",
    "IndentationError": "Os espaços no começo da linha não batem. Use 4 por nível.",
    "NameError": "Esse nome ainda não existe. Foi definido antes? Está escrito igual?",
    "TypeError": "A operação não combina com o tipo do valor. Veja o tipo com type().",
    "ValueError": "O tipo está certo, mas o valor não serve para essa operação.",
    "KeyError": "Essa chave não existe no dicionário. O .get() evita o erro.",
    "IndexError": "O índice passou do fim. O último item é len(lista) - 1.",
    "AttributeError": "Esse objeto não tem esse atributo ou método.",
    "ZeroDivisionError": "Não dá para dividir por zero. Teste o divisor antes.",
    "RecursionError": "A função se chamou vezes demais. Falta um caso de parada?",
    "FileNotFoundError": "O arquivo não existe nesse caminho.",
}


class SaidaLonga(BaseException):
    """Interrompe código que imprime sem parar.

    Herda de BaseException para que um `except Exception` do usuário não a engula.
    """


class _Saida(io.StringIO):
    def __init__(self):
        super().__init__()
        self.total = 0

    def write(self, texto):
        self.total += len(texto)
        if self.total > LIMITE_SAIDA:
            raise SaidaLonga
        return super().write(texto)


def _sem_input(*_):
    raise RuntimeError("input() não funciona aqui. Troque por um valor fixo.")


def _descrever_erro(erro):
    if isinstance(erro, SaidaLonga):
        return {
            "tipo": "SaidaLonga",
            "mensagem": "a saída passou do limite e foi cortada",
            "linha": None,
            "dica": "Algum loop está imprimindo sem parar?",
        }

    if isinstance(erro, SyntaxError):
        linha, mensagem = erro.lineno, erro.msg
    else:
        quadros = traceback.extract_tb(erro.__traceback__)
        linhas = [q.lineno for q in quadros if q.filename == ARQUIVO]
        linha, mensagem = (linhas[-1] if linhas else None), str(erro)

    tipo = type(erro).__name__
    return {"tipo": tipo, "mensagem": mensagem, "linha": linha, "dica": DICAS.get(tipo)}


def _novo_ambiente():
    return {"__name__": "__main__", "input": _sem_input}


def _valor_da_instrucao(no, ambiente):
    """Roda uma instrução. Só expressões soltas têm valor, como no REPL."""
    if isinstance(no, ast.Expr):
        return eval(compile(ast.Expression(no.value), ARQUIVO, "eval"), ambiente)
    exec(compile(ast.Module([no], []), ARQUIVO, "exec"), ambiente)
    return None


def executar(codigo, ambiente=None, ao_terminar=None):
    """Executa `codigo` instrução por instrução.

    Devolve {"passos": [...], "erro": None | {...}}. Cada passo tem a linha, o que
    foi impresso e o repr do valor, quando a instrução é uma expressão.
    `ao_terminar(no, valor, texto)` roda após cada instrução; os testes usam.
    """
    ambiente = _novo_ambiente() if ambiente is None else ambiente
    passos = []

    try:
        instrucoes = ast.parse(codigo, ARQUIVO).body
    except SyntaxError as erro:
        return {"passos": passos, "erro": _descrever_erro(erro)}

    total = 0
    for no in instrucoes:
        saida = _Saida()
        saida.total = total
        valor = erro = None
        try:
            with contextlib.redirect_stdout(saida):
                valor = _valor_da_instrucao(no, ambiente)
                representacao = None if valor is None else repr(valor)
        except (Exception, SaidaLonga, SystemExit, KeyboardInterrupt) as e:
            erro, representacao = _descrever_erro(e), None

        total = saida.total
        texto = saida.getvalue()
        if texto or representacao is not None:
            passos.append(
                {
                    "linha": no.lineno,
                    "codigo": ast.get_source_segment(codigo, no) if representacao else None,
                    "impresso": texto,
                    "valor": representacao,
                }
            )
        if erro:
            return {"passos": passos, "erro": erro}
        if ao_terminar:
            ao_terminar(no, valor, texto)

    return {"passos": passos, "erro": None}


def erro_de(funcao, *args):
    """Nome do erro que a chamada lança, ou None. Disponível nos testes dos desafios."""
    try:
        funcao(*args)
    except Exception as erro:
        return type(erro).__name__
    return None


def avaliar(codigo, testes):
    """Executa a resposta de um desafio e confere cada teste `expressão == esperado`."""
    ambiente = _novo_ambiente()
    resultado = executar(codigo, ambiente)
    if resultado["erro"]:
        return {**resultado, "testes": [], "passou": False}

    ambiente["erro_de"] = erro_de
    conferidos = []
    for teste in testes:
        comparacao = ast.parse(teste, mode="eval").body
        esperado = eval(ast.unparse(comparacao.comparators[0]), {})
        item = {
            "chamada": ast.get_source_segment(teste, comparacao.left),
            "esperado": repr(esperado),
        }
        try:
            with contextlib.redirect_stdout(_Saida()):
                recebido = eval(compile(ast.Expression(comparacao.left), ARQUIVO, "eval"), ambiente)
                # 7 e 7.0 valem igual; 1 e True, não
                mesmo_tipo = isinstance(recebido, bool) == isinstance(esperado, bool)
                ok = bool(recebido == esperado) and mesmo_tipo
                item |= {"recebido": repr(recebido), "ok": ok}
        except (Exception, SaidaLonga, SystemExit) as e:
            erro = _descrever_erro(e)
            item |= {"recebido": f"{erro['tipo']}: {erro['mensagem']}", "ok": False}
        conferidos.append(item)

    return {**resultado, "testes": conferidos, "passou": all(t["ok"] for t in conferidos)}
