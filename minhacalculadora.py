print("Vamos fazer alguns cálculos")

while True:
    print("Informe a operação que deseja realizar +, -, *, /, ^: ")
    operação = input()

    print("Informe o primeiro número: ")
    x = float(input())

    print("Informe o segundo número: ")
    y = float(input())

    if operação == "+":
        resultado = x + y
        print(resultado)

    elif operação == "-":
        resultado = x - y
        print(resultado)

    elif operação == "*":
        resultado = x * y
        print(resultado)

    elif operação == "/":
        resultado = x / y
        print(resultado)

    elif operação == "^":
        resultado = x ** y
        print(resultado)

    else:
        print("Operação inválida!")

    print("Deseja calcular novamente(s/n)?  ")
    resposta = input().strip().lower()
    if resposta != "s":
       print("Encerrando a calculadora. Até mais!")
       break