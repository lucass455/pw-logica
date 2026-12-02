def dobro():
    print(n * 2)

def triplo():
    print(n * 3)

def metade():
    print(n / 2)


n = int(input("Digite um número: "))

op  = ""

while op != "4":

    print("1- ver o dobro do número")
    print("2- ver o triplo do número")
    print("3- ver a metade do número")
    print("4- sair")

    op = input("Digite uma opção: ")

    if op == "1":
        dobro()

    elif op == "2":
        triplo()

    elif op == "3":
        metade()

    elif op == "4":
        break

    else:
        print("Digite uma opção que funcione")

