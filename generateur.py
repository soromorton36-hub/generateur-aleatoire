

import random

# PARAMETRES DU GENERATEUR
minimum = 1
maximum = 100
quantite = 5

def generer_numeros():
    if minimum > maximum:
        print("Erreur : plage invalide.")
        return

    if quantite > maximum - minimum + 1:
        print("Erreur : trop de numeros demandes.")
        return

    numeros = random.sample(
        range(minimum, maximum + 1),
        quantite
    )

    numeros.sort()

    print("\n===== GENERATEUR ALEATOIRE =====")
    print("Minimum :", minimum)
    print("Maximum :", maximum)
    print("Quantite :", quantite)
    print("\nVos numeros sont :")

    for numero in numeros:
        print(numero)

    print("===============================")

generer_numeros()
