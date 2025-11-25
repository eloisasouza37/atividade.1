# Questão 01
class Publicacao:
   def __init__(self,titulo,ano_publicacao):
   self.titulo = titulo
   self.ano_publicacao = ano_publicacao

   def descricao(self):
     return f “O livro {self.titulo} foi publicado no ano de {self.ano_publicacao}”

class Livro(Publicacao):
   def __init__(self,titulo,ano_publicacao,autor)
   super().__init__(titulo,ano_publicacao)
   self.autor = autor

   def descricao(self):
      super().descricao()
      return f”Autor: {self.autor}”

class Revista(Publicacao):
    def __init__(self, titulo, ano_publicacao, edicao):
        super().__init__(titulo, ano_publicacao)
        self.edicao = edicao

    def descrever(self):
        super().descrever()
        print(f"Edição: {self.edicao}")

# Exemplo de uso
livro1 = Livro("Sapiens", 2014, "Yuval Noah")
revista1 = Revista("National Geographic", 2024, "Maio")

print(livro1.descrever())
print(revista1.descrever())



# Questão 02
class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def exibir_info(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}")

class Carro(Veiculo):
    def __init__(self, marca, modelo, numero_portas):
        super().__init__(marca, modelo)
        self.numero_portas = numero_portas

    def exibir_info(self):
        super().exibir_info()
        print(f"Número de Portas: {self.numero_portas}")

class Moto(Veiculo):
    def __init__(self, marca, modelo, cilindradas):
        super().__init__(marca, modelo)
        self.cilindradas = cilindradas

    def exibir_info(self):
        super().exibir_info()
        print(f"Cilindradas: {self.cilindradas}")

# Exemplo de uso:
carro1 = Carro("Toyota", "Corolla", 4)
moto1 = Moto("Honda", "CBR500R", 500)

print("Informações do Carro:")
carro1.exibir_info()
print("\nInformações da Moto:")
moto1.exibir_info()


# Questão 03
class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base

class Gerente(Funcionario):
    def __init__(self, nome, salario_base, bonus):
        super().__init__(nome, salario_base)
        self.bonus = bonus

    def calcular_salario(self):
        return self.salario_base + self.bonus

class Programador(Funcionario):
    def __init__(self, nome, salario_base, horas_extras, valor_hora_extra):
        super().__init__(nome, salario_base)
        self.horas_extras = horas_extras
        self.valor_hora_extra = valor_hora_extra

    def calcular_salario(self):
        return self.salario_base + (self.horas_extras * self.valor_hora_extra)

# Criando instâncias de funcionários
funcionario1 = Gerente("Maria", 4000, 1000)
funcionario2 = Programador("João", 5000, 20, 50)
funcionario3 = Funcionario("Luan", 2000) 

# Lista de funcionários
lista_funcionarios = [funcionario1, funcionario2, funcionario3]

# Iterando sobre a lista e imprimindo os salários
for funcionario in lista_funcionarios:
    salario_calculado = funcionario.calcular_salario()
    print(f"Nome: {funcionario.nome}, Salário Calculado: R$ {salario_calculado:.2f}")


# Questão 04
class Conta:
    def __init__(self, titular, numero_conta, saldo=0):
        self.titular = titular
        self.numero_conta = numero_conta
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print(f"Depósito de R${valor:.2f} realizado. Novo saldo: R${self.saldo:.2f}")

    def extrato(self)
        print(f"Extrato da Conta {self.numero_conta}:")
        print(f"Titular: {self.titular}")
        print(f"Saldo atual: R${self.saldo:.2f}")


    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado. Novo saldo: R${self.saldo:.2f}")
            return True
        else:
            print("Saldo insuficiente.")
            return False

class ContaPoupanca(Conta):
    def render_juros(self, taxa):
        juros = self.saldo * (taxa / 100)
        self.saldo += juros
        print(f"Juros de R${juros:.2f} (taxa de {taxa}%) aplicados. Novo saldo: R${self.saldo:.2f}")

    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado na poupança. Novo saldo: R${self.saldo:.2f}")
            return True
        else:
            print("Saldo insuficiente para saque na poupança.")
            return False

class ContaCorrente(Conta):
    def __init__(self, titular, numero_conta, saldo=0, limite_cheque_especial=0):
        super().__init__(titular, numero_conta, saldo)
        self.limite_cheque_especial = limite_cheque_especial

    def sacar(self, valor):
        limite_total = self.saldo + self.limite_cheque_especial
        if limite_total >= valor:
            self.saldo -= valor
            print(f"Saque de R${valor:.2f} realizado na conta corrente. Novo saldo: R${self.saldo:.2f}")
            return True
        else:
            print("Limite de cheque especial excedido.")
            return False

# Exemplo de uso
conta_p = ContaPoupanca("Luana", "17845-6", 1000)
conta_p.depositar(200)
conta_p.sacar(500)
conta_p.render_juros(5)
conta_p.extrato()

conta_c = ContaCorrente("Lucas", "77511-2", 500, 200)
conta_c.depositar(100)
conta_c.sacar(700) # Usa R$100 do limite
conta_c.sacar(200) # Excede o limite
conta_c.extrato()