

class DadosPessoa:
    
    def __init__(self, nome, sobrenome, telefone, cpf, email):
        self.fullname = nome +''+ sobrenome
        self.tel = telefone
        self.cpf = cpf
        self.email = email

    def mostrarDadosPessoais(self):
        print(f"Seus dados pessoais:. Nome completo: {self.fullname} telefone: {self.tel}, cpf: {self.cpf}, email: {self.email}")

