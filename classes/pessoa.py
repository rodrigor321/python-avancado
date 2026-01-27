class Pessoa:
    def __init__(self, nome:str, altura:float, peso:float, energia:float, idade:int = 0):
        self.nome = nome
        self.altura = altura
        self.idade = idade
        self.peso = peso #peso em gramas
        self.energia = 100
        self.dormindo = False
#crie uma funcao comer onde por cada coisa que come engorda 100g
def comer(self, alimento:list[str]):
    for item in alimento:
        self.peso += 100
def falar(self):
    return "bla bla bla"
    
def andar(self):
    return "a pessoa esta a andar"

def crescer(self, cm:float = 2.5):
    self.altura += cm

#ate aos 21 anos por cada ano que a pessoa envelhecer cresce 2,5 cm
def envelhecer(self, anos:int = 1):
    for _ in range(anos):
        if self.idade < 21:
            self.crescer()
            
            self.idade += 1

def dormir(self):
    if self.acordado:
        self.acordado = False
        self.energia = 100
    
#crie um metodo para acordar,garanta que so acaorda se estiver a dormir 
def acordar(self):
    if not self.acordado:
        self.acordado = True


def __str__(self):
    return "class convertida para string "