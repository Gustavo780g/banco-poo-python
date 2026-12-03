"""Simulação de contas bancárias com herança e polimorfismo."""


class ContaBancaria:
    """Conta base: guarda o titular e controla o saldo privado."""

    def __init__(self, titular):
        self.titular = titular
        self.__saldo = 0

    def consultar_saldo(self):
        """Devolve o saldo atual sem alterá-lo."""
        return self.__saldo

    def depositar(self, valor):
        """Soma o valor quando ele é maior que zero."""
        if valor <= 0:
            return False
        self.__saldo += valor
        return True

    def sacar(self, valor):
        """Subtrai o valor quando ele é positivo e cabe no saldo."""
        if valor <= 0 or valor > self.__saldo:
            return False
        self.__saldo -= valor
        return True

    def tipo_conta(self):
        return "Conta bancaria"


class ContaCorrente(ContaBancaria):
    """Conta corrente: reutiliza o construtor e os movimentos da base."""

    def tipo_conta(self):
        return "Conta corrente"


class ContaPoupanca(ContaBancaria):
    """Conta poupança: reutiliza o construtor e os movimentos da base."""

    def tipo_conta(self):
        return "Conta poupanca"


class ContaSalario(ContaBancaria):
    """Conta salário: reutiliza o construtor e os movimentos da base."""

    def tipo_conta(self):
        return "Conta salario"


def _mostrar_operacao(conta, acao, valor, aceite):
    resultado = "aceita" if aceite else "recusada"
    print(
        f"  {acao} {valor} -> {aceite} ({resultado}); "
        f"saldo = {conta.consultar_saldo()}"
    )


if __name__ == "__main__":
    print("=== Testes oficiais ===")
    corrente = ContaCorrente("Ana")
    poupanca = ContaPoupanca("Bruno")

    print(f"Criada {corrente.tipo_conta()} de {corrente.titular}: saldo = {corrente.consultar_saldo()}")
    print(f"Criada {poupanca.tipo_conta()} de {poupanca.titular}: saldo = {poupanca.consultar_saldo()}")

    print("Conta corrente de Ana:")
    _mostrar_operacao(corrente, "depositar", 100, corrente.depositar(100))
    _mostrar_operacao(corrente, "sacar", 30, corrente.sacar(30))
    _mostrar_operacao(corrente, "sacar", 100, corrente.sacar(100))
    _mostrar_operacao(corrente, "depositar", -10, corrente.depositar(-10))
    _mostrar_operacao(corrente, "sacar", 0, corrente.sacar(0))
    print(f"Saldo final de Ana: {corrente.consultar_saldo()}")

    print("Conta poupanca de Bruno:")
    _mostrar_operacao(poupanca, "depositar", 200, poupanca.depositar(200))
    _mostrar_operacao(poupanca, "sacar", 50, poupanca.sacar(50))
    print(f"Saldo final de Bruno: {poupanca.consultar_saldo()}")

    salario = ContaSalario("Diana")
    print(f"Criada {salario.tipo_conta()} de {salario.titular}: saldo = {salario.consultar_saldo()}")
    print("Conta salario de Diana:")
    _mostrar_operacao(salario, "depositar", 80, salario.depositar(80))
    _mostrar_operacao(salario, "sacar", 30, salario.sacar(30))
    print(f"Saldo final de Diana: {salario.consultar_saldo()}")

    print("Polimorfismo:")
    contas = [corrente, poupanca, salario]
    for conta in contas:
        print(f"  {conta.titular}: {conta.tipo_conta()}, saldo = {conta.consultar_saldo()}")

    print("=== Testes complementares ===")
    base = ContaBancaria("Carlos")
    auxiliar = ContaCorrente("Carla")

    print(f"Tipo da classe base ({base.titular}): {base.tipo_conta()}")
    print(f"Saldo inicial de {auxiliar.titular}: {auxiliar.consultar_saldo()}")

    saldo_antes = auxiliar.consultar_saldo()
    saldo_depois = auxiliar.consultar_saldo()
    print(f"Duas consultas seguidas: {saldo_antes} e {saldo_depois}")

    _mostrar_operacao(auxiliar, "depositar", 0, auxiliar.depositar(0))
    _mostrar_operacao(auxiliar, "sacar", -5, auxiliar.sacar(-5))
    _mostrar_operacao(auxiliar, "depositar", 40, auxiliar.depositar(40))
    _mostrar_operacao(auxiliar, "sacar", 40, auxiliar.sacar(40))

    print(f"Saldo de Ana apos os testes complementares: {corrente.consultar_saldo()}")
    print(f"Saldo de Bruno apos os testes complementares: {poupanca.consultar_saldo()}")
    print(f"Saldo de Diana apos os testes complementares: {salario.consultar_saldo()}")
