def calc_aumento(salario):
    return (salario * 15) / 100

salario = float(input("Digite um salário: "))

novo_salario = calc_aumento() + salario

print(f"Seu salário era: {salario:.2f}, agora seu novo salário com 15% de aumento é: {novo_salario:.2f} R$!")