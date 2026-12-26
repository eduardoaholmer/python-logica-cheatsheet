# Python + Lógica: cola interativa

[![CI](https://github.com/eduardoaholmer/python-logica-cheatsheet/actions/workflows/ci.yml/badge.svg)](https://github.com/eduardoaholmer/python-logica-cheatsheet/actions/workflows/ci.yml)
![Python 3.14](https://img.shields.io/badge/python-3.14-3776AB)
![Pyodide](https://img.shields.io/badge/Pyodide-WebAssembly-654FF0)
![JavaScript sem framework](https://img.shields.io/badge/JavaScript-sem_framework-F7DF1E)
![PWA](https://img.shields.io/badge/PWA-offline-5A0FC8)

🇺🇸 [Read in English](README.en.md)

Uma cola de Python em português em que **os exemplos rodam no próprio navegador** e **cada resultado escrito na página é conferido pelo CI**. São 17 seções, do primeiro `nome = "Ana"` até classes, com um desafio no fim de cada assunto.

### [Abrir a cola →](https://eduardoaholmer.github.io/python-logica-cheatsheet/)

![Página inicial, com a lista de seções e o progresso dos desafios](assets/preview.png)

## O que dá para fazer

- **Rodar e editar qualquer exemplo.** É CPython compilado para WebAssembly, sem servidor. Expressões soltas mostram o valor, como no terminal, e os erros vêm com a linha e uma dica em português.
- **Resolver 16 desafios** com correção automática, que mostra o esperado e o que veio. O progresso fica salvo no navegador.
- **Buscar** por conceito, função ou trecho de código (`/` ou `Ctrl+K`).
- **Usar offline**, depois da primeira visita. Para o Python, depois do primeiro "Rodar".
- Tema claro e escuro, impressão em PDF, navegação por teclado e leitor de tela.

![Um desafio respondido com erro: a página mostra quais testes falharam, o esperado e o recebido](assets/desafio.png)

## A cola não pode mentir

Material de estudo com resultado errado é pior que nenhum. Por isso, `# →` no código é uma promessa:

```python
sorted(["Carla", "Ana", "Bruno"], key=len)
# → ["Ana", "Carla", "Bruno"]
```

O teste lê o `index.html`, executa cada bloco num ambiente limpo e compara o que o Python devolveu com o que está escrito. Se alguém escrever o resultado sem a seta, o teste cobra.

Quando escrevi essa checagem, ela mostrou que a versão que já estava no ar tinha erros: a ordem do `sorted` acima estava trocada, um `.count()` dizia 2 em vez de 3, e 6 dos 44 blocos quebravam se fossem copiados e executados sozinhos.

## Como funciona

```mermaid
flowchart LR
    subgraph Navegador
        P[index.html + js/] -- código --> W[Web Worker<br/>Pyodide]
        W -- passos, erro, testes --> P
    end
    M[python/motor.py] --> W
    M --> T[pytest no CI]
    H[index.html] -- blocos e resultados --> T
    E[exercicios/*.py] --> J[exercicios.json] --> P
    E --> T
```

O centro é o [`python/motor.py`](python/motor.py). Ele executa o código instrução por instrução e anota o que cada uma imprimiu ou devolveu. **O mesmo arquivo roda no navegador e nos testes**, então a correção que o aluno vê é a que o CI validou.

Decisões que valem explicação:

- **Python num Web Worker.** Um `while True` travaria a aba. No worker, depois de 5 segundos ele é encerrado, a página avisa e outro sobe no próximo "Rodar". Um `print` infinito é cortado antes disso, por tamanho.
- **O Python só é baixado no primeiro uso.** Quem veio só consultar não paga por isso.
- **Sem framework e sem build.** É uma página de leitura. O editor é um `<textarea>` transparente sobre o `<pre>` colorido, em cerca de 70 linhas.
- **Exercícios em arquivos `.py`.** Cada um traz enunciado, código inicial, solução e testes. O CI garante que a solução passa e que o código inicial **não** passa.

## Rodar localmente

```bash
git clone https://github.com/eduardoaholmer/python-logica-cheatsheet.git
cd python-logica-cheatsheet
python3 -m http.server
```

Abra <http://localhost:8000>. Precisa do servidor porque o navegador bloqueia módulos e workers em `file://`.

Para os testes, use Python 3.14:

```bash
pip install -r requirements-dev.txt
playwright install chromium

pytest -m "not navegador"   # exemplos, desafios e motor: menos de 1 s
pytest                      # tudo, incluindo a página num Chromium
```

## Contribuir com conteúdo

**Exemplo:** edite o `index.html`. O bloco precisa rodar sozinho, e resultado se escreve com `# →`. Explicação depois do resultado vem separada por dois espaços e travessão: `# → 3  — corta, não arredonda`.

**Desafio:** copie um arquivo de [`exercicios/`](exercicios), mude e rode `python3 ferramentas/gerar_exercicios.py`. Cada teste é uma linha no formato `chamada == esperado`.

## Estrutura

```
index.html          conteúdo da cola
style.css           temas, layout e impressão
js/                 módulos da página; worker.js roda o Python
python/motor.py     executa e corrige código (navegador e testes)
exercicios/         um .py por desafio
ferramentas/        gera exercicios.json
sw.js               modo offline
tests/              exemplos, desafios, motor e navegador
```

---

Feito por [Eduardo Agnes Holmer](https://github.com/eduardoaholmer)
