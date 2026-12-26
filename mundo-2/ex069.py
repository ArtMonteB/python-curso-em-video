# Interface
print(20 * "-")
print("CADASTRE UMA PESSOA")
print(20 * "-")

maior = 0
homens = 0
m20 = 0

# Estrutura de repetição e condições
while True:
    opção = ""
    sexo = ""
    idade = int(input("Idade: "))
    if idade > 18:
        maior += 1
    while sexo not in ("M","F"):
        sexo = input("Sexo [M/F]: ").strip().upper()

    if sexo == "M":
        homens += 1
    if sexo == "F" and idade < 20:
        m20 += 1
    while opção not in ("S","N"):
        opção = input("Você deseja continuar [S/N]? ").strip().upper()
    if opção == "N":
        break


# Dados cadastrados
if maior == 1:
    print(f"Foi cadastrada {maior} pessoa maior de 18 anos")
elif maior == 0:
    print("Não houve pessoa maior de 18 anos cadastrada")
else:
    print(f"Foram cadastradas {maior} pessoas maiores de 18 anos")

if homens == 1:
    print(f"Foi cadastrado somente {homens} homem")
elif homens == 0:
    print("Não houve homens cadastrados")
else:
    print(f"Foram cadastrados {homens} homens")

if m20 == 1:
    print(f"Foi cadastrada somente {m20} mulher menor de 20 anos")
elif m20 == 0:
    print("Não houve mulheres menores de 20 anos cadastradas")
else:
    print(f"Foram cadastradas {m20} mulheres menores de 20 anos")
