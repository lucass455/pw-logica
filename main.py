quant_horas = float(input("Quantas horas você trabalha por semana? "))
preco_hora = float(input("Qual o preço da sua hora? "))

sal_semanal = quant_horas * preco_hora
sal_mensal = sal_semanal * 4

print("===== SALÁRIOS =====")
print(f"\nSeu salário semanal = horas por semana: {quant_horas}h x preço da hora {preco_hora} R$")
print(f"\nLogo... Seu salário semanal é de: {sal_semanal:.2f} R$")
print(f"\nE seu salário mensal é de: {sal_mensal:.2f} R$\n")