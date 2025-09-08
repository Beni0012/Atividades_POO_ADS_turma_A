
from Conta_bancaria import ContaBank
from Pessoa import DadosPessoa

DaviDoL_conta = ContaBank("123-4", "corrente", "25468-30", "314,56",)
davidol_dados = DadosPessoa("davi", " do l", "4002-8922", "123.456.789-10", "davidol@gmail.com")

davidol_dados.mostrarDadosPessoais()
DaviDoL_conta.mostrar_saldo()
DaviDoL_conta.mostrar_dados_da_conta()

