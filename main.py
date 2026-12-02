def calcular_dobro(n):
    return n * 2

def calcular_triplo(n):
    return n * 3

def calcular_metade(n):
    return n / 2


n = int(input("Digite um número: "))

dobro = calcular_dobro(n)
triplo = calcular_triplo(n)
metade = calcular_metade(n)

print(f"\nDobro: {dobro}")
print(f"\nTriplo: {triplo}")
print(f"\nMetade: {metade}")
