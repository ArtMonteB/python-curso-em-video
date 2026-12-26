# Variáveis de contagem
s = 0
milmais = 0
baratoP = 0
baratoN = ""

# Interface
print(35 * "-")
print("LOJA DO GERENTE QUE ENDOIDOU")
print(35 * "-")

# Estrutura de repetição
while True:
    nome = input("Nome do produto: ").strip().capitalize()
    preço = float(input("Preço do produto: R$"))
    s += preço
    if preço > 1000:
        milmais += 1
    opção = ""
    while opção not in ("S","N"):
        opção = input("Quer continuar? [S/N] ").strip().upper()
    if preço < baratoP or baratoP == 0:
        baratoN = nome
        baratoP = preço
    if opção == "N":
        break

# Output
if milmais == 1:
    print(f"{milmais} produto custou mais que R$1000")
elif milmais > 1:
    print(f"{milmais} produtos custaram mais que R$1000")
else:
    print("Nenhum produto custou mais que R$1000") 

print(f"O valor total da compra foi R${s :.2f}")
print(f"O produto mais barato foi {baratoN} que custa {baratoP}")



