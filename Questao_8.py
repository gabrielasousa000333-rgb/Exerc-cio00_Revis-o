soma = 0

for i in range(5):
    numero = int(input(f"Dígite um número {i+1}:"))
    soma += numero


media = soma / 5

print(f"A soma dos número inseridos é {soma}. ")
print(f"A media dos número inseridos é {media}. ")