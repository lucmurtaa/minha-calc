from calc import add, subtract, multiply, divide, power, sqrt


def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def main():
    menu = (
        "\nCalculadora simples\n"
        "1) Soma\n"
        "2) Subtração\n"
        "3) Multiplicação\n"
        "4) Divisão\n"
        "5) Potência (a^b)\n"
        "6) Raiz quadrada\n"
        "0) Sair\n"
    )

    while True:
        print(menu)
        choice = input("Escolha uma opção: ").strip()

        try:
            if choice == "0":
                print("Até logo!")
                break
            elif choice == "1":
                a = get_number("Primeiro número: ")
                b = get_number("Segundo número: ")
                print("Resultado:", add(a, b))
            elif choice == "2":
                a = get_number("Primeiro número: ")
                b = get_number("Segundo número: ")
                print("Resultado:", subtract(a, b))
            elif choice == "3":
                a = get_number("Primeiro número: ")
                b = get_number("Segundo número: ")
                print("Resultado:", multiply(a, b))
            elif choice == "4":
                a = get_number("Dividendo: ")
                b = get_number("Divisor: ")
                print("Resultado:", divide(a, b))
            elif choice == "5":
                a = get_number("Base (a): ")
                b = get_number("Expoente (b): ")
                print("Resultado:", power(a, b))
            elif choice == "6":
                a = get_number("Número: ")
                print("Resultado:", sqrt(a))
            else:
                print("Opção inválida. Tente novamente.")
        except Exception as e:
            print("Erro:", e)


if __name__ == "__main__":
    main()
