"""As datas da revisão, calculadas pelo mesmo js/agenda.js que a página usa."""

import json
from datetime import datetime

import pytest
from conftest import RAIZ
from playwright.sync_api import expect

pytestmark = pytest.mark.navegador
PERGUNTAS = {p["id"]: p for p in json.loads((RAIZ / "perguntas.json").read_text())}


def agendar(pagina, registro, acertou, hoje):
    return pagina.evaluate(
        "async a => (await import('./js/agenda.js')).agendar(...a)", [registro, acertou, hoje]
    )


def test_acertar_no_dia_leva_a_1_3_7_e_16_dias(pagina):
    registro, dias = None, []
    hoje = "2027-01-10"
    while registro is None or registro["proxima"]:
        registro = agendar(pagina, registro, True, hoje)
        if registro["proxima"]:
            passou = datetime.fromisoformat(registro["proxima"]) - datetime.fromisoformat(hoje)
            dias.append(passou.days)
            hoje = registro["proxima"]
    assert dias == [1, 3, 7, 16]


def test_errar_volta_para_o_comeco(pagina):
    registro = {"etapa": 3, "proxima": "2027-01-10"}
    assert agendar(pagina, registro, False, "2027-01-10") == {"etapa": 0, "proxima": "2027-01-11"}


def test_atrasar_conta_a_partir_do_dia_da_resposta(pagina):
    registro = {"etapa": 0, "proxima": "2027-01-10"}
    assert agendar(pagina, registro, True, "2027-01-20") == {"etapa": 1, "proxima": "2027-01-23"}


def test_acertar_antes_da_hora_nao_muda_nada(pagina):
    registro = {"etapa": 1, "proxima": "2027-01-10"}
    assert agendar(pagina, registro, True, "2027-01-08") == registro


@pytest.mark.parametrize(
    ("hoje", "amanha"),
    [
        ("2027-01-31", "2027-02-01"),
        ("2026-12-31", "2027-01-01"),
        ("2028-02-28", "2028-02-29"),
        ("2027-02-28", "2027-03-01"),
    ],
)
def test_virar_o_mes_e_o_ano(pagina, hoje, amanha):
    assert agendar(pagina, None, True, hoje)["proxima"] == amanha


def responder(tela, certo=True):
    """Responde a pergunta que está na tela, seja qual for."""
    enunciado = tela.locator(".pergunta").get_attribute("aria-label")
    p = next(p for p in PERGUNTAS.values() if p["enunciado"].replace("`", "") == enunciado)
    texto = (p["certa"] if certo else p["erradas"][0])["texto"].replace("`", "")
    opcoes = tela.locator(".opcao")
    textos = [o.strip() for o in opcoes.evaluate_all("os => os.map(o => o.textContent)")]
    opcoes.nth(textos.index(texto)).click()


def test_pergunta_volta_no_dia_da_revisao(pagina):
    revisao = pagina.locator("#revisao")
    pagina.clock.set_fixed_time(datetime(2027, 1, 31, 22, 0))
    cartao = pagina.locator("#loops .perguntas")
    cartao.locator("summary").click()
    responder(cartao, certo=False)
    expect(revisao).to_contain_text("Nada para revisar hoje. Volta 1 pergunta amanhã.")

    pagina.clock.set_fixed_time(datetime(2027, 2, 1, 8, 0))
    pagina.reload()
    expect(revisao).to_contain_text("Revisar hoje: 1 pergunta")
    revisao.get_by_role("button", name="Começar").click()
    responder(revisao)
    revisao.get_by_role("button", name="Terminar").click()
    expect(revisao).to_contain_text("Volta 1 pergunta em 4 de fevereiro.")


def test_exportar_e_importar_em_outro_navegador(pagina, navegador, endereco, tmp_path):
    cartao = pagina.locator("#loops .perguntas")
    cartao.locator("summary").click()
    responder(cartao)
    pagina.get_by_text("Guardar ou trazer meu progresso").click()
    with pagina.expect_download() as baixado:
        pagina.get_by_role("button", name="Exportar").click()
    arquivo = tmp_path / "progresso.json"
    baixado.value.save_as(arquivo)

    outro = navegador.new_page()
    outro.goto(endereco)
    outro.locator("#revisao input[type=file]").set_input_files(arquivo)
    expect(outro.locator("#revisao")).to_contain_text("Progresso importado.")
    expect(outro.locator("#revisao")).to_contain_text("Volta 1 pergunta amanhã.")

    arquivo.write_text('{"outra": "coisa"}')
    outro.locator("#revisao input[type=file]").set_input_files(arquivo)
    expect(outro.locator("#revisao")).to_contain_text("Nada foi mudado.")
    expect(outro.locator("#revisao")).to_contain_text("Volta 1 pergunta amanhã.")
    outro.close()
