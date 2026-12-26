import json
import re
from collections import Counter

import pytest
from conftest import ler_aulas
from gerar_perguntas import DESTINO, LACUNA, TIPOS, gerar, o_que_aparece
from motor import executar

PERGUNTAS = json.loads(gerar())
AULAS = ler_aulas()
todas = pytest.mark.parametrize("p", PERGUNTAS, ids=lambda p: p["id"])


def do_tipo(tipo):
    escolhidas = [p for p in PERGUNTAS if p["tipo"] == tipo]
    return pytest.mark.parametrize("p", escolhidas, ids=lambda p: p["id"])


@pytest.fixture(autouse=True)
def _pasta_temporaria(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


@todas
def test_uma_so_alternativa_certa_e_todas_explicadas(p):
    opcoes = [p["certa"], *p["erradas"]]
    assert 3 <= len(opcoes) <= 4
    assert len({" ".join(o["texto"].split()) for o in opcoes}) == len(opcoes)
    assert all(o["porque"].strip() for o in opcoes)
    assert p["tipo"] in TIPOS


@todas
def test_link_da_aula_existe(p):
    assert p["aula"] in AULAS[p["secao"]].ids


@todas
def test_codigo_so_quebra_quando_a_pergunta_diz(p):
    erro = executar(p["codigo"].replace(LACUNA, p["certa"]["texto"]))["erro"]
    if p["tipo"] == "aparece" and erro:  # o erro é a própria resposta
        assert p["certa"]["texto"].endswith(erro["tipo"])
        return
    assert (erro and erro["tipo"]) == p.get("lanca")


@do_tipo("complete")
def test_so_a_certa_completa_o_codigo(p):
    assert p["codigo"].count(LACUNA) == 1
    assert "Dá erro" not in p["mostra"]
    for errada in p["erradas"]:
        assert o_que_aparece(p["codigo"].replace(LACUNA, errada["texto"])) != p["mostra"], errada


@do_tipo("complete")
def test_erro_citado_na_explicacao_acontece_mesmo(p):
    for errada in p["erradas"]:
        citado = re.search(r"`(\w+Error)`", errada["porque"])
        if citado:
            erro = executar(p["codigo"].replace(LACUNA, errada["texto"]))["erro"]
            assert erro and erro["tipo"] == citado[1], errada


def test_quatro_perguntas_por_aula():
    assert Counter(p["secao"] for p in PERGUNTAS) == dict.fromkeys(AULAS, 4)


def test_ids_unicos():
    assert len({p["id"] for p in PERGUNTAS}) == len(PERGUNTAS)


def test_json_esta_atualizado():
    assert DESTINO.read_text(encoding="utf-8") == gerar(), (
        "rode: python3 ferramentas/gerar_perguntas.py"
    )
