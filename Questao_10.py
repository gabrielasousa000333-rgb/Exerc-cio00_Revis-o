num =int(input("Montar a tabuada de: "))
inicio = int(input("Começar pr: "))
fim = int(input("Terminar em: "))

print(f"Vou montar um tabuada de {num} começando em {inicio} e terminando em {fim}: ")

for i in range(inicio, fim + 1):
    resul = num * i
    print(f"{num} x {i} = {resul}: ")