from motor import avaliar, executar


def test_expressao_solta_mostra_o_valor_como_no_repl():
    passos = executar("x = 2\nx + 1\nprint('oi')")["passos"]
    assert [(p["linha"], p["valor"], p["impresso"]) for p in passos] == [
        (2, "3", ""),
        (3, None, "oi\n"),
    ]


def test_erro_traz_linha_dica_e_o_que_rodou_antes():
    resultado = executar("print('antes')\ndef f():\n    return 1 / 0\nf()")
    assert resultado["passos"][0]["impresso"] == "antes\n"
    assert resultado["erro"]["tipo"] == "ZeroDivisionError"
    assert resultado["erro"]["linha"] == 3
    assert resultado["erro"]["dica"]


def test_erro_de_sintaxe():
    erro = executar("if True\n    pass")["erro"]
    assert (erro["tipo"], erro["linha"]) == ("SyntaxError", 1)


def test_print_infinito_e_cortado():
    resultado = executar(
        "while True:\n    try:\n        print('x')\n    except Exception:\n        pass"
    )
    assert resultado["erro"]["tipo"] == "SaidaLonga"


def test_input_explica_por_que_nao_funciona():
    assert "input()" in executar("input('nome: ')")["erro"]["mensagem"]


def test_exit_nao_derruba_o_motor():
    assert executar("raise SystemExit")["erro"]["tipo"] == "SystemExit"


def test_avaliar_mostra_esperado_e_recebido():
    resultado = avaliar("def f(x):\n    return x", ["f(1) == 1", "f(2) == 3"])
    assert not resultado["passou"]
    assert resultado["testes"][1] == {
        "chamada": "f(2)",
        "esperado": "3",
        "recebido": "2",
        "ok": False,
    }


def test_avaliar_nao_confunde_1_com_true():
    assert not avaliar("def f():\n    return 1", ["f() == True"])["passou"]
    assert avaliar("def f():\n    return 1.0", ["f() == 1"])["passou"]


def test_avaliar_sobrevive_a_resposta_que_quebra():
    resultado = avaliar("def f():\n    return [][0]", ["f() == 1"])
    assert resultado["testes"][0]["recebido"].startswith("IndexError")


def test_avaliar_com_nome_que_nao_foi_definido():
    resultado = avaliar("", ["f() == 1"])
    assert resultado["testes"][0]["recebido"].startswith("NameError")
