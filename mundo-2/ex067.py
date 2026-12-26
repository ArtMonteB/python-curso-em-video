print(40 * "-")
while True:
    n = int(input("Quer ver a tabuada de qual número? "))
    if n < 0:
        break
    for c in range(1, 11):
        m = n * c
        print(f"{n} x {c} = {m}")
print("FIM!")
print(40 * "-")
