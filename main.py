produto1 = input("\nDigite o nome do primeiro produto: ")
preco1 = float(input("Digite seu preço: "))
quantidade1 = int(input("Digite sua quantidade: "))

produto2 = input("\nDigite o nome do segundo produto: ")
preco2 = float(input("Digite seu preço: "))
quantidade2 = int(input("Digite sua quantidade: "))

produto3 = input("\nDigite o nome do terceiro produto: ")
preco3 = float(input("Digite seu preço: "))
quantidade3 = int(input("Digite sua quantidade: "))

print("\n===== CARRINHO =====")
print(f"\nProduto: {produto1}")
print(f"quantidade: {quantidade1} x preço: {preco1}")
print(f"Total: {quantidade1 * preco1}")

print(f"\nProduto: {produto2}")
print(f"quantidade: {quantidade2} x preço: {preco2}")
print(f"Total: {quantidade1 * preco2}")

print(f"\nProduto: {produto3}")
print(f"quantidade: {quantidade3} x preço: {preco3}")
print(f"Total: {quantidade3 * preco3}")




