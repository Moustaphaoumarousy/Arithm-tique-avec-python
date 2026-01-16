"""
Exercice 3.

Programmer une  fonction recursive renvoyant un couple (u, v) de coefficients de Bezout 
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

def bezout_recursive(a: int, b: int):
    
    if b ==0:
        return(1,0)
    
    else:
        # Appel recursif avec b et a mod b
        q = a // b
        r = a // b
        
        # Appel recursif sur (b, r)
        u_prime, v_prime = bezout_recursive(b, r)
        
        u = v_prime
        v = u_prime - q * v_prime
    return(u, v)

        