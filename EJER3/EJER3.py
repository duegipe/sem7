
while True:
    num = int(input("Ingrese numero: "))
    suma = 0

    for i in range (1,num+1):
        suma += i
        print(i, end=" ")
    print("\n\nSuma:  ",suma)

    opc = print("\n¿Desea continuar? (Presione N para salir)")
    
    if opc == "N" : break