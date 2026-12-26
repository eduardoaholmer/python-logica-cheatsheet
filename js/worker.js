// Roda Python fora da thread da página. Um `while True` trava só este worker,
// e js/python.js pode matá-lo.
const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';

async function preparar() {
  const [{ loadPyodide }, motor] = await Promise.all([
    import(`${PYODIDE}pyodide.mjs`),
    fetch(new URL('../python/motor.py', import.meta.url)).then(r => {
      if (!r.ok) throw new Error(`motor.py: HTTP ${r.status}`);
      return r.text();
    }),
  ]);
  const pyodide = await loadPyodide({ indexURL: PYODIDE });
  pyodide.FS.mkdirTree('/motor');
  pyodide.FS.writeFile('/motor/motor.py', motor);

  // Tudo atravessa como JSON: não sobra objeto Python preso do lado do JavaScript
  return pyodide.runPython(`
import json, sys
sys.path.insert(0, "/motor")
import motor

def atender(pedido):
    pedido = json.loads(pedido)
    if pedido["testes"] is None:
        return json.dumps(motor.executar(pedido["codigo"]))
    return json.dumps(motor.avaliar(pedido["codigo"], pedido["testes"]))

atender
`);
}

const preparo = preparar();
preparo.then(
  () => postMessage({ tipo: 'pronto' }),
  erro => postMessage({ tipo: 'falha', mensagem: String(erro) }),
);

addEventListener('message', async ({ data }) => {
  const atender = await preparo;
  postMessage({ tipo: 'resultado', resultado: JSON.parse(atender(JSON.stringify(data))) });
});
