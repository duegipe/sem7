def ejer4():
    g = input("Genere una contraseña: ")
  
    print ("---------------------------------------------")
    print ("            VALIDE SU CONTRASEÑA             ")
    print ("                                             ")
    print ("           1.Ud.tiene 3 intentos             ")
    print ("                                             ")
    print ("---------------------------------------------")
    
    intentos = 3

    while intentos >0:
        c= input("\Ingrese su contraseña: ")

        if g == c:
           print("\nAcceso concebido! Bienvenido.")
           break
        else:
            intentos-=1
            print(f"Contraseña incorrecta.Tienes {intentos} intentos")
    else: print("\nCerrando Programa.Ud no puede ingresar el sistema!")
ejer4()