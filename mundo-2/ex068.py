from random import randint

print(10 * "-=-")
print("VAMOS JOGAR PAR OU ÍMPAR")
print(10 * "-=-")
v = 0
while True:
    opção = ""
    pc = randint(0, 10)
    humano = int(input("Digite um valor: "))
    total = pc + humano
    while opção not in ("P", "I"):
        opção = input("Par ou Ímpar? [P/I] ").strip().upper()
    if total % 2 == 0:
        texto = "PAR"
    else:
        texto = "ÍMPAR"
    print(30 * "-")
    print(
        f"Você jogou {humano} e o computador jogou {pc}. Total de {total} DEU {texto}"
    )
    print(30 * "-")
    if total % 2 == 0 and opção == "P" or total % 2 != 0 and opção == "I":
        v += 1
        situação = "VOCÊ GANHOU!"
        print(situação)
        print(30 * "-")
    else:
        situação = "VOCÊ PERDEU!"
        break
print(10 * "-=-")
print(situação)
print(10 * "-=-")
if v == 1:
    texto2 = "vez"
else:
    texto2 = "vezes"
if v >= 1:
    print(f"Você ganhou {v} {texto2}!")
