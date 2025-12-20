# MI PROYECTO FINAL DE LOGICA DE PROGRAMACION 
#ULTIMA VERSION
def saludar():
    print(""" Hola me presento soy un estudiante de ciberseguridad""")


saludar()
saludar()


import random

print("""                               BIENVENIDO A MI JUEGO  
                              INTENTALO Y NO TE DECEPCIONES
                                      NO TE RINDAS """)

def obtener_palabra_aleatorio():
    palabras=["perro","equitacion","sistemas","logica","capitan","soldado","celular","letras","vehiculo"]
    palabra_aleatoria=random.choice(palabras)
    return palabra_aleatoria

def mostrar_tablero(palabra_secreta, letras_adivinadas):
    tablero=""
    for letra in palabra_secreta:
        if letra in letras_adivinadas:
            tablero+=letra
        else:
            tablero+="_"
    print(tablero)

def jugar_ahorcado():
    palabra_secreta=obtener_palabra_aleatorio()
    letras_adivinadas=[]
    intentos_restantes=6

    while intentos_restantes>0:
        mostrar_tablero(palabra_secreta, letras_adivinadas )
        letra=input("introduce una letra: ").lower()

        if letra in letras_adivinadas:
            print("ya se registra esa letra, intentalo nuevamente")
            continue

        if letra in palabra_secreta:
            letras_adivinadas.append(letra)
            if set(letras_adivinadas)==set(palabra_secreta):
                print("felicitaciones, has ganado")
                break
        else:
            intentos_restantes-=1
            print(f"letra incorrecta. te quedan {intentos_restantes}")
    if intentos_restantes==0:
        print(f"has perdido. la palabra secreta era: {palabra_secreta}")

jugar_ahorcado()

def despedida():
    print("Mucha gracias, Bye-bye")

despedida()
despedida()