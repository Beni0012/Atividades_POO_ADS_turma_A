
# class Animal:

#     def __init__(self, nome, peso, cor, vacinado):
#         self.nome = nome
#         self.peso = peso
#         self.cor = cor
#         self.vacinado = vacinado

#     def exibirmsn(self):
#         print(f"o nome do animal é: {self.nome}, o peso é: {self.peso}")

#     def exibirCor(self):
#         print(f"a cor do animal é: {self.cor}")

#     def exibirVacina(self):
#         print(f"o animal é vacinado? {self.vacinado}")

# gato = Animal("pitoca", "3 toneladas", "azul", True)

# gato.exibirCor()
# gato.exibirmsn()
# gato.exibirVacina()

class Veiculo:

    def __init__(self, marca, modelo, cor, rodas, ano):
        self.marca = marca
        self.cor = cor
        self.rodas = rodas
        self.ano = ano
        self.modelo = modelo
    
    def mostrarAtributos(self):
        print(f"O veículo é um: {self.marca}, a cor é: {self.cor}, quantidade de rodas: {self.rodas}, o modelo é {self.modelo}, o ano do modelo é: {self.ano}")

bicicleta = Veiculo("absolute","nero 4", "grafite",2,2021, )
bicicleta.mostrarAtributos()
carro = Veiculo("toyota","corolla", "branco",4,2015)
carro.mostrarAtributos()

        
