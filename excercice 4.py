"""
Exercice 4.

Programmer une  fonction iterative renvoyant un couple (u, v) de coefficients de Bezout 
de deux entiers a, b (donc tels que au + bv = a ^ b).
"""
"""
Definition:
    
En mathématiques, et plus précisément en arithmétique élémentaire, le théorème de 
Bachet-Bézout ou identité de Bézout est un résultat d'arithmétique élémentaire, qui 
prouve l'existence de solutions à l'équation diophantienne linéaire :
                                ax + by = PGCD(a,b)
d'inconnues x et y entiers relatifs, où a et b sont des coefficients entiers relatifs 
et où pgcd(a, b) est le plus grand commun diviseur de a et b.
"""

def bezout_iteratif(a: int, b: int):
    u1, v1 = 1, 0
    u2, v2 = 0, 1
    
    while b != 0:
        q = a // b   #quotient
        a, b = b, a%b
        u1, u2 = u2, u1-q*u2
        v1, v2 = v2, v1-q*v2
        
    return(u1, v1)

        