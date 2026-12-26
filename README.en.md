# Python + Logic: an interactive cheat sheet

[![CI](https://github.com/eduardoaholmer/python-logica-cheatsheet/actions/workflows/ci.yml/badge.svg)](https://github.com/eduardoaholmer/python-logica-cheatsheet/actions/workflows/ci.yml)
![Python 3.14](https://img.shields.io/badge/python-3.14-3776AB)
![Pyodide](https://img.shields.io/badge/Pyodide-WebAssembly-654FF0)
![Vanilla JavaScript](https://img.shields.io/badge/JavaScript-vanilla-F7DF1E)
![PWA](https://img.shields.io/badge/PWA-offline-5A0FC8)

🇧🇷 [Leia em português](README.md)

A Python cheat sheet for Portuguese-speaking beginners where **every example runs in the browser** and **every result printed on the page is checked by CI**. It has 17 sections, from variables to classes. Each topic has a short lesson, questions that come back over the following days, and auto-graded challenges. The page itself is in Portuguese.

### [Open the cheat sheet →](https://eduardoaholmer.github.io/python-logica-cheatsheet/)

![Home page with the section list and challenge progress](assets/preview.png)

## What it does

- **Run and edit any example.** It is CPython compiled to WebAssembly, with no server. Bare expressions show their value, as in the REPL, and errors come with the line number and a hint in Portuguese.
- **Help on the spot.** A "Está com dúvida?" (stuck?) button opens the topic's lesson right there: 16 lessons, with runnable examples.
- **Play with the formula.** In six topics you change the inputs and watch the code and the result change together, such as which letters a slice picks or which branch an `if` takes.
- **64 quick questions** to answer before running the code. Each wrong option is a real beginner mistake and explains why it fails, with a link to that part of the lesson.
- **Spaced review.** Answered questions come back after 1, 3, 7 and 16 days. Get one wrong and it starts over.
- **48 auto-graded challenges**, one easy, one medium and one hard per topic, showing expected and received values.
- **Progress you can take with you.** Everything stays in the browser, with no account. Export a file to continue on another device.
- **Search** by concept, function or code snippet (`/` or `Ctrl+K`).
- **Works offline** after the first visit. Python works offline after the first run.
- Light and dark themes, PDF printing, keyboard and screen reader support.

![A question answered wrong: the page marks the right option, explains the mistake and links to the lesson](assets/pergunta.png)

![A challenge with a wrong answer, listing which tests failed](assets/desafio.png)

## The page is not allowed to lie

Study material with a wrong result is worse than none, so `# →` in a code block is a promise:

```python
sorted(["Carla", "Ana", "Bruno"], key=len)
# → ["Ana", "Carla", "Bruno"]
```

The test suite reads `index.html` and the lessons, runs each block in a clean environment and compares what Python returned with what the page says. A result written without the arrow fails the build too.

When I wrote this check, it showed that the version already online had mistakes: the `sorted` order above was wrong, a `.count()` claimed 2 instead of 3, and 6 of the 44 blocks crashed when copied and run on their own.

The same goes for the questions:

- In "what does it print?", nobody types the right answer. The generator runs the code and uses what Python returned.
- In "fill in the blank", CI tries every option: the right one must give the promised result, and the wrong ones must not.
- If an explanation says an option raises `TypeError`, a test checks that it does.

## How it works

```mermaid
flowchart LR
    subgraph Browser
        P[index.html + js/] -- code --> W[Web Worker<br/>Pyodide]
        W -- steps, error, tests --> P
    end
    M[python/motor.py] --> W
    M --> T[pytest in CI]
    H[index.html + aulas/] -- blocks and results --> T
    E[exercicios/ + perguntas/] --> J[.json] --> P
    E --> T
```

The core is [`python/motor.py`](python/motor.py). It runs code statement by statement and records what each one printed or returned. **The same file runs in the browser and in the tests**, so the grading a student sees is the grading CI validated.

- **Python lives in a Web Worker.** A `while True` would freeze the tab. In the worker, it is terminated after 5 seconds, the page explains why, and the next run starts a new one. An endless `print` is cut earlier, by output size.
- **Python is only downloaded on first use.** People who came just to look something up don't pay for it.
- **No framework, no build step.** This is a reading page. The editor is a transparent `<textarea>` over the highlighted `<pre>`, in about 70 lines.
- **Challenges are plain `.py` files** holding the prompt, starter code, solution and tests. CI checks that the solution passes and that the starter code does **not**.
- **Review dates are plain text.** `'2027-02-01'` sorts correctly and ignores time zones and daylight saving. The logic lives in [`js/agenda.js`](js/agenda.js), apart from the UI, with its own tests for month ends and leap years.

## Run locally

```bash
git clone https://github.com/eduardoaholmer/python-logica-cheatsheet.git
cd python-logica-cheatsheet
python3 -m http.server      # then open http://localhost:8000
```

Tests need Python 3.14:

```bash
pip install -r requirements-dev.txt
playwright install chromium

pytest -m "not navegador"   # content and engine: under 1 s
pytest                      # everything, including the page in Chromium
```

---

Made by [Eduardo Agnes Holmer](https://github.com/eduardoaholmer)
