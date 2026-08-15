n1 = int(input("Dígite o primeiro número : "))
n2 = int(input("Dígite o segundo número : "))

inicio = min(n1, n2)
fim = max(n1, n2)

for num in range(inicio + 1, n2):
    print(num, end=" ")