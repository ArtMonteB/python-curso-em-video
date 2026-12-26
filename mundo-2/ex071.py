# Interface
print(25 * "=")
print("BANCO CURSO EM VÍDEO")
print(25 * "=")

valor = int(input("Que valor você quer sacar? R$"))
nota50 = nota20 = nota10 = nota1 = 0
subtotal_50 = valor
while True:
    if subtotal_50 >= 50:
        subtotal_50 -= 50
        nota50 += 1
    else:
        break

subtotal_20 = subtotal_50

while True:
    if subtotal_20 >= 20:
        subtotal_20 -= 20
        nota20 += 1
    else:
        break 

subtotal_10 = subtotal_20

while True:
    if subtotal_10 >= 10:
        subtotal_10 -= 10
        nota10 +=1
    else:
        break

subtotal_1 = subtotal_10

while True:
    if subtotal_1 >= 1:
        subtotal_1 -= 1
        nota1 += 1
    else:
        break
print(25 * "=")
if nota50 != 0:
    print(f"Total de {nota50} cédulas de R$50")
if nota20 != 0:
    print(f"Total de {nota20} cédulas de R$20")
if nota10 != 0:
    print(f"Total de {nota10} cédulas de R$10")
if nota1 != 0:
    print(f"Total de {nota1} cédulas de R$1")
print(25 * "=")

print("VOLTE SEMPRE AO BANCO CURSO EM VÍDEO!!")


