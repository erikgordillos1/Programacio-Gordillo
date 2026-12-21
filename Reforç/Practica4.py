secret = 7
intentos = 4

while intentos > 0:
    guess = int(input("Adivina el número secreto (entre 1 y 10): "))
    
    if guess == secret:
        print("¡Felicidades! Has adivinado el número secreto.")
        break

    elif guess < secret:
        intentos -= 1
        print(f"Demasiado bajo")
    elif guess > secret:
        intentos -= 1
        print(f"Demasiado alto")
    else:
        intentos -= 1
        print(f"Incorrecto")