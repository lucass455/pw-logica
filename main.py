print("\n===== CALCULADORA DE TEMPERATURAS =====")

print("\n1- Celsius para fahrenheit")
print("2- Fahrenheit para celsius")

op = input("\nO que você quer calcular? ")

if op == "1":
    celsius = float(input("Temperatura em celsius: "))
    fahrenheit = (celsius * 1.8) + 32
    print(f"{celsius}°C = {fahrenheit:.1f}°F")

elif op == "2":
    fahrenheit = float(input("Temperatura em fahrenheit: "))
    celsius = (fahrenheit - 32) / 1.8
    print(f"{fahrenheit}°F = {celsius:.1f}°C")

else:
    print("Opção inválida")

