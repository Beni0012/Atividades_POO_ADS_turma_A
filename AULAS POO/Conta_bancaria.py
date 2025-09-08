
# ações:
# - exibir saldo
# - exibir dados pessoais
# - exibir dados da conta

class ContaBank:

    def __init__(self, agencia, tipo_de_conta, numero_da_conta, saldo):
        self.agc = agencia
        self.typecount = tipo_de_conta
        self.countNumb = numero_da_conta
        self.saldo = saldo

    def mostrar_saldo(self):
        print(f"O saldo da sua conta é de: {self.saldo}.")
    
    def mostrar_dados_da_conta(self):
        print(f"Seus dados bancários: Tipo de conta: {self.typecount}, Agência: {self.agc}, Número da conta: {self.countNumb},")
    

    