import random

senha = ""

caracteres = "ytfhrbjc7358%$&#@"

for digito in range(8):
    aleatorio = random.choice(caracteres)
    senha += aleatorio

    print("-" * 20)
    print(senha)
    print("-" * 20)

