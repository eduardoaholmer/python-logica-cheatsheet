"""Usa a página num Chromium real, com o Pyodide baixado do CDN."""

import json
import re

import pytest
from conftest import RAIZ
from playwright.sync_api import expect

pytestmark = pytest.mark.navegador
CARREGAR_PYTHON = 60_000
TOTAL = len(json.loads((RAIZ / "exercicios.json").read_text()))


def escrever(area, codigo):
    area.fill(codigo)


def test_todos_os_exemplos_rodam_no_navegador(pagina):
    """O CPython do CI e o Pyodide são builds diferentes; aqui vale o segundo."""
    blocos = pagina.locator(".code-block:has(.rodar)")
    assert blocos.count() > 50
    for i in range(blocos.count()):
        bloco = blocos.nth(i)
        bloco.get_by_role("button", name=re.compile("^Rodar")).click()
        expect(bloco.locator(".saida")).to_be_visible(timeout=CARREGAR_PYTHON)
        erro = bloco.locator(".saida-erro")
        assert erro.count() == 0, f"{bloco.locator('pre').inner_text()}\n{erro.all_inner_texts()}"


def test_editar_rodar_e_restaurar(pagina):
    bloco = pagina.locator("#loops .code-block").first
    bloco.get_by_role("button", name="Editar").click()
    escrever(bloco.locator("textarea"), "6 * 7")
    bloco.locator("textarea").press("Control+Enter")
    expect(bloco.locator(".saida")).to_contain_text("6 * 7 → 42", timeout=CARREGAR_PYTHON)
    bloco.get_by_role("button", name="Restaurar").click()
    expect(bloco.locator("pre")).to_contain_text("for nome in nomes")


def test_editor_indenta_e_nao_prende_o_teclado(pagina):
    bloco = pagina.locator("#loops .code-block").first
    bloco.get_by_role("button", name="Editar").click()
    area = bloco.locator("textarea")
    escrever(area, "")
    area.press_sequentially("if True:")
    area.press("Enter")
    area.press_sequentially("x = 1")
    expect(area).to_have_value("if True:\n    x = 1")
    area.press("Escape")
    area.press("Tab")
    expect(area).not_to_be_focused()


def test_loop_infinito_e_cortado_e_o_python_volta(pagina):
    bloco = pagina.locator("#loops .code-block").first
    bloco.get_by_role("button", name="Editar").click()
    area, rodar = bloco.locator("textarea"), bloco.locator(".rodar")
    escrever(area, "while True:\n    pass")
    rodar.click()
    expect(bloco.locator(".saida")).to_contain_text("Tempo esgotado", timeout=CARREGAR_PYTHON)
    escrever(area, "1 + 1")
    rodar.click()
    expect(bloco.locator(".saida")).to_contain_text("1 + 1 → 2", timeout=CARREGAR_PYTHON)


def test_resolver_desafio_guarda_o_progresso(pagina):
    ex = json.loads((RAIZ / "exercicios.json").read_text())[0]
    pagina.locator("#progresso-proximo").click()
    desafio = pagina.locator(f"#desafio-{ex['id']}")
    conferir = desafio.get_by_role("button", name="Conferir")

    conferir.click()
    expect(desafio.locator(".saida")).to_contain_text("0 de 3 testes", timeout=CARREGAR_PYTHON)
    escrever(desafio.locator("textarea"), ex["solucao"])
    conferir.click()
    expect(desafio.locator(".saida")).to_contain_text("Resolvido!")

    pagina.reload()
    expect(pagina.locator("#progresso-contagem")).to_have_text(f"1 de {TOTAL} desafios resolvidos.")
    expect(desafio).to_have_class(re.compile("resolvido"))
    expect(pagina.locator('nav a[href="#variaveis"]')).to_have_attribute("data-feitos", "1/3")


def test_busca_filtra_os_cards(pagina):
    pagina.keyboard.press("/")
    pagina.keyboard.type("dataclass")
    expect(pagina.locator("main .card:visible")).to_have_count(1)
    pagina.keyboard.press("Escape")
    expect(pagina.locator("#loops")).to_be_visible()


def test_funciona_offline_depois_do_primeiro_uso(pagina):
    pagina.evaluate("navigator.serviceWorker.ready")
    pagina.reload()  # agora com o service worker no controle
    rodar = pagina.locator("#listas .rodar").first
    saida = pagina.locator("#listas .saida").first
    rodar.click()
    expect(saida).to_be_visible(timeout=CARREGAR_PYTHON)

    pagina.context.set_offline(True)
    pagina.reload()
    rodar.click()
    expect(saida).to_contain_text("len(t) → 4", timeout=CARREGAR_PYTHON)
    pagina.locator("#classes .aula-abrir").click()  # nunca aberta com internet
    expect(pagina.locator("#aula-classes")).to_contain_text("Para decorar")
    expect(pagina.locator(".perguntas")).to_have_count(16)


@pytest.mark.parametrize("largura", [360, 768, 1280])
def test_nada_vaza_para_o_lado(pagina, largura):
    pagina.set_viewport_size({"width": largura, "height": 800})
    pagina.evaluate("""() => {
        document.querySelectorAll('details').forEach(d => { d.open = true; });
        document.querySelectorAll('.aula-abrir').forEach(b => b.click());
    }""")
    expect(pagina.locator(".aula-decorar")).to_have_count(pagina.locator(".aula-abrir").count())
    expect(pagina.locator(".desafio textarea")).to_have_count(TOTAL)
    assert pagina.evaluate("document.documentElement.scrollWidth") <= largura


def test_aula_abre_na_secao_e_o_codigo_dela_roda(pagina):
    botao = pagina.locator("#loops .aula-abrir")
    aula = pagina.locator("#aula-loops")
    botao.click()
    expect(aula).to_contain_text("Pense assim")
    aula.locator(".rodar").first.click()
    expect(aula.locator(".saida").first).to_contain_text("[2, 3, 4]", timeout=CARREGAR_PYTHON)
    aula.get_by_role("button", name="Fechar aula").click()
    expect(aula).to_be_hidden()
    expect(botao).to_be_focused()


def test_link_abre_a_aula_no_trecho_certo(pagina):
    pagina.evaluate("location.hash = '#aula-loops-range'")
    trecho = pagina.locator("#aula-loops-range")
    expect(trecho).to_be_focused()
    expect(trecho).to_be_in_viewport()


def test_errar_uma_pergunta_explica_e_leva_ao_trecho_da_aula(pagina):
    perguntas = json.loads((RAIZ / "perguntas.json").read_text())
    pergunta = next(p for p in perguntas if p["secao"] == "loops")
    cartao = pagina.locator("#loops .perguntas")
    cartao.locator("summary").click()
    expect(cartao).not_to_contain_text(pergunta["certa"]["porque"].split("`")[0])

    errada = pergunta["erradas"][0]
    cartao.locator(".opcao").filter(has_text=re.compile(f"^{re.escape(errada['texto'])}$")).click()
    expect(cartao.locator(".opcao.errada")).to_have_count(1)
    expect(cartao.locator(".opcao.certa")).to_contain_text(pergunta["certa"]["texto"])
    expect(cartao.locator(".pergunta-retorno")).to_contain_text(errada["porque"].split("`")[0])
    expect(cartao.locator(".desafio-situacao")).to_have_text("1 de 4")

    cartao.get_by_role("link", name="Ver este trecho na aula").click()
    expect(pagina.locator(f"#{pergunta['aula']}")).to_be_in_viewport()

    cartao.get_by_role("button", name="Próxima pergunta").click()
    expect(cartao).to_contain_text("Pergunta 2 de 4")


def test_menu_mostra_quantos_desafios_da_secao_faltam(pagina):
    exercicios = json.loads((RAIZ / "exercicios.json").read_text())
    dos_loops = [ex["id"] for ex in exercicios if ex["secao"] == "loops"]
    item = pagina.locator('nav a[href="#loops"]')
    for quantos, marca in ((1, "1/3"), (3, "✓")):
        progresso = {i: {"resolvido": True} for i in dos_loops[:quantos]}
        pagina.evaluate("p => localStorage.setItem('cola:desafios', p)", json.dumps(progresso))
        pagina.reload()
        expect(item).to_have_attribute("data-feitos", marca)


def test_mexer_na_formula_muda_o_codigo_e_o_resultado(pagina):
    formula = pagina.locator("#loops .formula")
    formula.get_by_role("button", name="Rodar").click()
    expect(formula).to_contain_text("[1, 3, 5, 7, 9]", timeout=CARREGAR_PYTHON)

    formula.get_by_label("passo").fill("3")
    expect(formula.locator("pre")).to_have_text("list(range(1, 10, 3))")
    expect(formula).to_contain_text("[1, 4, 7]")
    expect(formula.locator(".regua .dentro")).to_have_text(["1", "4", "7"])

    formula.get_by_label("passo").press("ArrowUp")
    expect(formula).to_contain_text("[1, 5, 9]")

    formula.get_by_role("button", name="Contra a mão").click()
    expect(formula).to_contain_text("Lista vazia")
    formula.get_by_role("button", name="Passo zero").click()
    expect(formula).to_contain_text("ValueError")
    formula.get_by_label("fim").fill("999")
    expect(formula).to_contain_text("de -10 a 20")


def rodar_formula(pagina, secao):
    formula = pagina.locator(f"#{secao} .formula")
    formula.get_by_role("button", name="Rodar").click()
    expect(formula.locator(".formula-valor").first).to_be_visible(timeout=CARREGAR_PYTHON)
    return formula


def test_formula_dos_booleanos(pagina):
    formula = rodar_formula(pagina, "operadores")
    expect(formula.locator(".atual td")).to_have_text(["True", "False", "False", "True", "False"])
    formula.get_by_label("b é verdadeiro").check()
    expect(formula.locator(".atual td")).to_have_text(["True", "True", "True", "True", "False"])


def test_formula_do_if_mostra_o_que_nem_foi_lido(pagina):
    formula = rodar_formula(pagina, "condicionais")
    expect(formula.locator(".rodou")).to_contain_text("elif nota >= 6")
    formula.get_by_label("nota").fill("9.5")
    expect(formula.locator(".rodou")).to_contain_text("if nota >= 9")
    expect(formula.locator(".ignorado")).to_have_count(2)


def test_formula_da_fatia(pagina):
    formula = rodar_formula(pagina, "strings")
    expect(formula).to_contain_text("'choc'")
    formula.get_by_role("button", name="Ao contrário").click()
    expect(formula.locator("pre")).to_contain_text("s[::-1]")
    expect(formula).to_contain_text("'etalocohc'")
    formula.get_by_role("button", name="As 3 últimas").click()
    expect(formula.locator(".dentro")).to_have_count(3)


def test_formula_da_comprehension(pagina):
    formula = rodar_formula(pagina, "funcoes-avancadas")
    formula.get_by_label("expressão").select_option("n ** 2")
    expect(formula).to_contain_text("[4, 16, 36]")
    formula.get_by_label("condição").select_option("n > 10")
    expect(formula.locator(".ignorado")).to_have_count(6)


def test_formula_da_copia(pagina):
    formula = rodar_formula(pagina, "pegadinhas")
    expect(formula).to_contain_text("Uma lista só")
    formula.get_by_label("como criar b").select_option("b = a.copy()")
    expect(formula).to_contain_text("Duas listas separadas")
    expect(formula).to_contain_text("a → [1, 2]")


def test_todas_as_aulas_rodam_no_navegador(pagina):
    abrir = pagina.locator(".aula-abrir")
    assert abrir.count() == 16
    for i in range(abrir.count()):
        abrir.nth(i).click()
    expect(pagina.locator(".aula-decorar")).to_have_count(16)
    blocos = pagina.locator(".aula .code-block:has(.rodar)")
    for i in range(blocos.count()):
        bloco = blocos.nth(i)
        bloco.get_by_role("button", name=re.compile("^Rodar")).click()
        expect(bloco.locator(".saida")).to_be_visible(timeout=CARREGAR_PYTHON)
        assert bloco.locator(".saida-erro").count() == 0, bloco.locator("pre").inner_text()
