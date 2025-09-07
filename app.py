from datetime import date, datetime
from abc import ABC, abstractmethod

# ======================
# CLASSES DE CLIENTE
# ======================

class Cliente:
    def __init__(self, endereco: str):
        self.endereco = endereco
        self.contas = []

    def realizar_transacao(self, conta, transacao):
        transacao.registrar(conta)

    def adicionar_conta(self, conta):
        self.contas.append(conta)


class PessoaFisica(Cliente):
    def __init__(self, nome: str, cpf: str, data_nascimento: date, endereco: str):
        super().__init__(endereco)
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento


# ======================
# CLASSES DE CONTA
# ======================

class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append(
            {
                "tipo": transacao.__class__.__name__,
                "valor": transacao.valor,
                "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
            }
        )


class Conta:
    def __init__(self, numero: int, cliente: Cliente):
        self.saldo = 0
        self.numero = numero
        self.agencia = "0001"
        self.cliente = cliente
        self.historico = Historico()

    def saldo_atual(self):
        return self.saldo

    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int):
        return cls(numero, cliente)

    def sacar(self, valor: float):
        if valor > self.saldo:
            print("❌ Saldo insuficiente.")
            return False
        elif valor <= 0:
            print("❌ Valor inválido.")
            return False
        else:
            self.saldo -= valor
            print(f"✅ Saque de R$ {valor:.2f} realizado com sucesso.")
            return True

    def depositar(self, valor: float):
        if valor <= 0:
            print("❌ Valor inválido.")
            return False
        else:
            self.saldo += valor
            print(f"✅ Depósito de R$ {valor:.2f} realizado com sucesso.")
            return True


class ContaCorrente(Conta):
    def __init__(self, numero: int, cliente: Cliente, limite: float = 500, limite_saques: int = 3):
        super().__init__(numero, cliente)
        self.limite = limite
        self.limite_saques = limite_saques
        self.saques_realizados = 0

    def sacar(self, valor: float):
        if valor > self.limite:
            print("❌ O valor excede o limite de saque.")
            return False
        if self.saques_realizados >= self.limite_saques:
            print("❌ Limite de saques diários atingido.")
            return False
        if super().sacar(valor):
            self.saques_realizados += 1
            return True
        return False


# ======================
# CLASSES DE TRANSAÇÃO
# ======================

class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self):
        pass

    @abstractmethod
    def registrar(self, conta: Conta):
        pass


class Saque(Transacao):
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta: Conta):
        if conta.sacar(self.valor):
            conta.historico.adicionar_transacao(self)


class Deposito(Transacao):
    def __init__(self, valor: float):
        self._valor = valor

    @property
    def valor(self):
        return self._valor

    def registrar(self, conta: Conta):
        if conta.depositar(self.valor):
            conta.historico.adicionar_transacao(self)


# ======================
# TESTE DO SISTEMA
# ======================

if __name__ == "__main__":
    cliente1 = PessoaFisica(
        nome="João Silva",
        cpf="12345678900",
        data_nascimento=date(1990, 5, 20),
        endereco="Rua A, 123"
    )

    conta1 = ContaCorrente(numero=1, cliente=cliente1)
    cliente1.adicionar_conta(conta1)

    # Realizando operações
    deposito = Deposito(1000)
    cliente1.realizar_transacao(conta1, deposito)

    saque = Saque(200)
    cliente1.realizar_transacao(conta1, saque)

    print("\n📋 Histórico de Transações:")
    for t in conta1.historico.transacoes:
        print(t)

    print(f"\n💰 Saldo final: R$ {conta1.saldo_atual():.2f}")
