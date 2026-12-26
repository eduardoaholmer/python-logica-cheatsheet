"""O site não tem build, então nada além destes testes avisa sobre arquivo esquecido."""

import json
import re

from conftest import RAIZ


def test_service_worker_lista_todos_os_arquivos():
    lista = re.search(r"ARQUIVOS = \[(.*?)\];", (RAIZ / "sw.js").read_text(), re.S)[1]
    locais = set(re.findall(r"'([^']+)'", lista)) - {"./"}
    assert not [a for a in locais if not (RAIZ / a).is_file()]
    assert {f"js/{m.name}" for m in (RAIZ / "js").glob("*.js")} <= locais
    assert {f"aulas/{a.name}" for a in (RAIZ / "aulas").glob("*.html")} <= locais


def test_prism_do_service_worker_e_o_da_pagina():
    prism = re.search(r"PRISM = '([^']+)'", (RAIZ / "sw.js").read_text())[1]
    assert (RAIZ / "index.html").read_text().count(f'src="{prism}') == 2


def test_manifesto_aponta_para_icones_que_existem():
    manifesto = json.loads((RAIZ / "manifest.webmanifest").read_text())
    assert all((RAIZ / i["src"]).is_file() for i in manifesto["icons"])
