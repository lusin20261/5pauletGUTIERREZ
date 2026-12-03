print("====================================")
print("       MI CALCULADORA       ")
print("====================================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.sumar")
    print("2.restar")
    print("3.salir")
    print("..............................")

    opcion = input("Elige una opción")

    if opcion == "1":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        num2 = int(num2)
        print("El resultado de la suma es:",num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer número: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo número: ")
        print("El resultado de la resta es:",num1-num2)

    elif opcion == "3":
        print("¡Gracias por usar la calculadora!")
        break
    else:
        print("¡Gracias por usar la calculadora!")