s = c = 0
while True:
    n = int(input("Digite um número(999 para parar): "))
    if n == 999:
        break
    s += n
    c += 1
if c == 1:
    texto = f"Foi digitado {c} número"
else:
    texto = f"Foram digitados {c} números"
print(f"{texto}.")
print(f"A soma é igual a {s}.")
