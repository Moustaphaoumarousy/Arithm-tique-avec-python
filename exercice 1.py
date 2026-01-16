"""
On se propose d’écrire plusieurs fonctions calculant le pgcd de deux entiers avec l’algorithme d’Euclide.
Écrire une fonction itérative pgcd1.
Modifier pgcd1 en une fonction pgcd2 renvoyant non seulement le pcgd, mais aussi la description des étapes de l’algorithme d’Euclide.
Écrire une fonction récursive pgcd3.
"""

def pgcd1 (x1:int, x2:int)->int :
    
    x1, x2 = abs(x1), abs(x2)
    if x1 == 0 and x2 == 0:
        raise ValueError ("Le PGCD de (0, 0) est indéfini.")
    while x2 != 0:
        x1, x2= x2, x1 % x2
    return(x1)


def pgcd2 (x1:int, x2:int) :
    
    x1, x2 = abs(x1), abs(x2)
    if x1 == 0 and x2 == 0:
        raise ValueError ("Le PGCD de (0, 0) est indéfini.")
    
    steps = []
    while x2 != 0:
        steps.append((x1, x2))
        x1, x2 = x2, x1 % x2
    steps.append((x1,x2))
    return(f"le pgcd de ({x1}, {x2}) egale {x1} et les etapes sont {steps}")


def pgcd3 (x1:int, x2:int) -> int:
    
    x1, x2 = abs(x1), abs(x2)
    if x1 == 0 and x2 == 0:
        raise ValueError ("Le PGCD de (0, 0) est indéfini.")
    if x2 == 0:
        return x1
    return(pgcd3(x2, x1 % x2))
