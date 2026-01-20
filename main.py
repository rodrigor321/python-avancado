"""""nome = "Rodrigo"
print("Ola", nome)

#escreva na consola a mensagem "Ola Rodrigo" de tres formas diferentes
print("Ola", nome)
print(f"Ola {nome}")
print("Ola " + nome)

n1 = 10
n2 = 10.0

soma = n1 + n2
print(soma)


idade = 10

if idade >= 18:
    print("Maior de idade")
    
else:
    print("Menor de idade")
    
    
#exercicio: verificar se a pessoa e adulta, adolescente ou crianca
if idade > 18:
    print("A pessoa e adulta")
elif idade >= 12:
    print("A pessoa e adolescente")
else:
    print("A pessoa e criança")
    
   

input_nota1 = input("Escreve a primeira nota: ")
input_nota2 = input("Escreve a segunda nota: ")

nota1 = float(input_nota1)
nota2 = float(input_nota2)

if nota1 >= 10 and nota2 >= 10:
    print("Aprovado")
elif nota1 >= 10 or nota2 >= 10:
    print("Recuperação")
else:
    print("Reprovado")
    
    
    



print("1 - Olá Mundo")
print("2 - Bom dia")
print("3 - Boa noite")

escolha = int(input("Escolha uma opção: "))

match escolha : 
    case 1:
        print("Olá Mundo")
    case 2:
        print("Bom dia")
    case 3:
        print("Boa noite")
    case default:
        print("Opção inválida")


    
    
#loops

#faca uma app que mostre o resultado da tabuada.
#deve pedir o num da tabuada entr 1 a 10

num = int(input("Escreve o numero da tabuada (1-10): "))
if num < 1 or num > 10:
    print("Numero invalido")
else:
    for i in range(1, 11):
        resultado = num * i
        print(f"{num} x {i} = {resultado}")


#adapete a app anterior para repetir ate o utilizador escrever 0 para sair        

while True:
    print("Menu:")
    print("1 - Olá Mundo")
    print("2 - Bom dia")
    print("3 - Boa noite")
    print("0 - Sair")

    escolha = int(input("Escolha uma opção: "))

    match escolha : 
        case 1:
            print("Olá Mundo")
        case 2:
            print("Bom dia")
        case 3:
            print("Boa noite")
        case 0:
            print("Saindo do programa.")
            break
        case _:
            print("Opção inválida")    

#listas adicionar,remover,contar elementos

lst = [1, 2, 3, 4, 5]
print(lst)
lst.append(6)
print(lst)
lst.remove(3)
print(lst)
lst.pop()
print(lst)

cnt = lst.count(2)
print(cnt)

print(len(lst))
print(lst.__len__())

nome = "joao"
print(nome.__len__())

#dar print a 1 valor da lista
print(lst[0])

#crie um programa que peca ao utilizador 5 nomes, mostre a lista dos nomes pedidos 
nomes = []
for i in range(5):
    nome = input("Escreve um nome: ")
    nomes.append(nome)
    print(nomes)
    
    
#crie um programa que peca ao utilizador nomes ate ser inserido "0",
# e mostre os nomes pedidos , deve mostrar um nome por linha
 nomes = []
while True:
    nome = input("Escreva um nome (ou 0 para sair): ")
    if nome == "0":
        break
    nomes.append(nome)
    print("Nomes inseridos ")
for nome in nomes:
    print(nome)"""""


    
#dicionarios

aluno = {
    "nome": "João",
    "media": 12,
    "estado": "aprovado"
}
print(aluno["nome"])

aluno["escola"] = "atec"
print(aluno)

aluno["escola"] = "IEFP"
print(aluno)
aluno.popitem()
print(aluno)

#Funcao 
def nome():
    print("antes")
    pass
    print("depois")
    
def soma(val1, val2):
    return val1 + val2
res= soma(val1=12, val2=8)
print(res)

def soma2(val1: int, val2: int)-> int:
    return val1 + val2

res2= soma(val1=121, val2=12)
print(res2)

def demo (num: int, num2):
    pass

