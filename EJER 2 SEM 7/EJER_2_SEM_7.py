import random

secreto = random.randint(1,20)
intentos = 3
print("*************************************************")
print("*        Bienvenidos al Juego Adivinador        *")
print("*                                               *")
print("*  1.Ud. debe adivinar el numero entre 1 y 20   *")
print("*           2.Ud.tiene 3 intentos               *")
print("*    3.Se le dara una pista por cada falla      *")
print("*************************************************")

while intentos >0:
    num = int(input("\nIngrese numero: "))

    if num == secreto : 
        print("\nAdivinaste el numero!")
        break 
    else:
        intentos-=1 
        if num < secreto:
            print(f"Pista: El numero es mayor. Ud. tiene {intentos} Intento ")
        else:
            print(f"Pista: El numero es menor. Ud. tiene {intentos} Intento ")
else:print("\nNo lograste adivinar el numero ",secreto)
