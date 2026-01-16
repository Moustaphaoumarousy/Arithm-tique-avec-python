"""
Ecrire une fonction python renvoyant le ppcm de deux entiers

"""

def ppcm (x1 : int, x2 : int):
    
    x1, x2 = abs(x1), abs(x2)
    
    if x1 == 0 and x2 == 0:
        raise ValueError ("Le PPCM de (0, 0) est indéfini.")
    
    if x1 == 0 or x2 == 0:
        return 0
    
    if x1<x2:
        x1,x2=x2,x1
    
    i = 1
    while i*x1 % x2 !=0:
        i = i +1
    return i*x1

print(ppcm(12, 2))

# aussi on peut
"""
PPCM utilisant la relation : PPCM(a, b) = |a * b| / PGCD(a, b). C'est l'algorithme le plus efficace

def ppcm(a: int, b: int) -> int:
    
    # Conversion en valeurs absolues
    a_abs, b_abs = abs(a), abs(b)
    
    # Cas où les deux nombres sont nuls
    if a_abs == 0 and b_abs == 0:
        raise ValueError("Le PPCM de (0, 0) est indéfini")
    
    # Cas où un des nombres est nul
    if a_abs == 0 or b_abs == 0:
        return 0
    
    # Calcul du PGCD avec l'algorithme d'Euclide
    def calcul_pgcd(x: int, y: int) -> int:
        return x if y == 0 else calcul_pgcd(y, x % y)
    
    pgcd_value = calcul_pgcd(a_abs, b_abs)
    
    # Application de la formule PPCM(a, b) = |a × b| ÷ PGCD(a, b)
    return (a_abs * b_abs) // pgcd_value

"""

# ou bien

""" 
En utilisant le module Maths

import math

def ppcm_std(a: int, b: int) -> int:
    #Version utilisant math.gcd (Python 3.5+)
    a_abs, b_abs = abs(a), abs(b)
    
    if a_abs == 0 and b_abs == 0:
        raise ValueError("PPCM(0, 0) indéfini")
    
    if a_abs == 0 or b_abs == 0:
        return 0
    
    return abs(a * b) // math.gcd(a_abs, b_abs)


"""