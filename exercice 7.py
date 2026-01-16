from functools import reduce

# 1. Fonction de base pour le PGCD de deux nombres
def pgcd_deux(a: int, b: int) -> int:
    """PGCD de deux nombres (algorithme d'Euclide)"""
    while b != 0:
        a, b = b, a % b
    return abs(a)


# 2. Fonction de base pour le PPCM de deux nombres
def ppcm_deux(a: int, b: int) -> int:
    """PPCM de deux nombres utilisant le PGCD"""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // pgcd_deux(a, b)


# 3. PGCD d'une liste de nombres avec reduce
def pgcd_liste(liste: list[int]) -> int:
    """
    Calcule le PGCD d'une liste de nombres entiers.
    Utilise reduce pour appliquer pgcd_deux successivement.
    Args:
        nombres: Liste d'entiers (au moins 1 élément)
    Returns:
        Le PGCD de tous les nombres
    Raises:
        ValueError: Si la liste est vide
    """
    if not liste:
        raise ValueError("La liste ne peut pas être vide")
    
    return reduce(pgcd_deux, liste)


# 4. PPCM d'une liste de nombres avec reduce
def ppcm_liste(liste: list[int]) -> int:
    """
    Calcule le PPCM d'une liste de nombres entiers.
    Utilise reduce pour appliquer ppcm_deux successivement.
    Args:
        nombres: Liste d'entiers (au moins 1 élément)
    Returns:
        Le PPCM de tous les nombres
    Raises:
        ValueError: Si la liste est vide
    """
    if not liste:
        raise ValueError("La liste ne peut pas être vide")
    
    return reduce(ppcm_deux, liste)

