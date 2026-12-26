# titulo: Conta bancária
# secao: classes
# nivel: difícil
# enunciado: Crie a classe `Conta`, que começa com `saldo` 0. `depositar(valor)` soma. `sacar(valor)` subtrai, ou lança `ValueError` se faltar saldo. Os dois devolvem o saldo novo.
# dica: O saldo mora em `self.saldo`, criado no `__init__`. Teste o saldo antes de subtrair.

# %% inicial
class Conta:
    def __init__(self):
        ...

    def depositar(self, valor):
        ...

    def sacar(self, valor):
        ...

# %% solucao
class Conta:
    def __init__(self):
        self.saldo = 0

    def depositar(self, valor):
        self.saldo += valor
        return self.saldo

    def sacar(self, valor):
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= valor
        return self.saldo

# %% testes
Conta().saldo == 0
Conta().depositar(100) == 100
[(c := Conta()).depositar(100), c.sacar(30), c.saldo] == [100, 70, 70]
erro_de(Conta().sacar, 1) == "ValueError"
