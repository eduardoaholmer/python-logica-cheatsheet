import functools
import sys
import threading
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest
from playwright.sync_api import expect, sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(RAIZ / "python"), str(RAIZ / "ferramentas")]


class Pagina(HTMLParser):
    """Extrai do index.html o que os testes precisam, sem dependência externa."""

    def __init__(self, secao=None):
        super().__init__()
        # Uma aula é só um pedaço de página: quem lê diz de que seção ela é
        self.secoes = [{"id": secao, "numero": None, "aula": False}] if secao else []
        self.nav, self.ids, self.links = [], [], []
        self.blocos = []  # (seção, linha no HTML, código)
        self.celulas = []  # (linha no HTML, texto) dos <code> fora de <pre>
        self._destino = None
        self._em_pre = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and attrs.get("href", "").startswith("http"):
            self.links.append(attrs["href"])
        if tag == "section":
            self.secoes.append({"id": attrs["id"], "numero": None, "aula": "data-aula" in attrs})
        elif tag == "a" and attrs.get("href", "").startswith("#"):
            self.nav.append(attrs["href"][1:])
        elif tag == "pre":
            self._em_pre = True
        elif tag == "span" and attrs.get("class") == "num":
            self._destino = ("numero", None, [])
        elif tag == "code":
            python = attrs.get("class") == "language-python"
            tipo = "bloco" if python else None if self._em_pre else "celula"
            self._destino = (tipo, self.getpos()[0], [])

    def handle_data(self, data):
        if self._destino:
            self._destino[2].append(data)

    def handle_endtag(self, tag):
        if tag == "pre":
            self._em_pre = False
        if tag not in ("code", "span") or not self._destino:
            return
        tipo, linha, partes = self._destino
        texto, self._destino = "".join(partes), None
        if tipo == "numero":
            self.secoes[-1]["numero"] = texto
        elif tipo == "bloco":
            self.blocos.append((self.secoes[-1]["id"], linha, texto))
        elif tipo == "celula":
            self.celulas.append((linha, texto))


def ler_pagina():
    pagina = Pagina()
    pagina.feed((RAIZ / "index.html").read_text(encoding="utf-8"))
    return pagina


def ler_aulas():
    aulas = {}
    for caminho in sorted((RAIZ / "aulas").glob("*.html")):
        aulas[caminho.stem] = Pagina(secao=caminho.stem)
        aulas[caminho.stem].feed(caminho.read_text(encoding="utf-8"))
    return aulas


class Servidor(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass


@pytest.fixture(scope="module")
def endereco():
    servidor = ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(Servidor, directory=str(RAIZ))
    )
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{servidor.server_port}/"
    servidor.shutdown()


@pytest.fixture(scope="module")
def navegador():
    with sync_playwright() as p:
        aberto = p.chromium.launch()
        yield aberto
        aberto.close()


@pytest.fixture
def pagina(navegador, endereco):
    contexto = navegador.new_context(viewport={"width": 1280, "height": 800})
    pagina = contexto.new_page()
    erros = []
    pagina.on("pageerror", lambda e: erros.append(str(e)))
    pagina.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pagina.goto(endereco)
    expect(pagina.locator("#progresso")).to_be_visible()
    yield pagina
    contexto.close()
    assert not erros
