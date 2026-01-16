"""
Exercice 2.
Écrire une fonction Python diviseurs renvoyant la liste des diviseurs 
d’un entier n≥0. Avec la fonction pgcd1 de l’exercice précédent, 
vérifier que les diviseurs communs à 210 et à 330 sont bien les 
diviseurs de leur pgcd.

"""

def diviseurs (n : int):
    liste = []
    if n<0 :
        return("Le nombre renseigné doit etre positif")
    else:
        dividante = n // 2
        for i in range (1,dividante+1):
            if n%i ==0:
                liste.append(i)
        return liste
    
