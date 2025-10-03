p = i = 0

while True:
    num = int(input("Ingrese numero: "))
    
    if num<0:
        break
    if(num % 2 ==0): p+=1
    else: i+=1
    

print("\nCantidad de Pares: ", p)
print("\nCantidad de Impares: ", i)

