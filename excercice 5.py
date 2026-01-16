"""
Former la liste m12 des cinquante premiere multiples de l'entier 12 dans N*, puis la liste m15 des 
cinquante premiers multiples de l'entier 15 dans N*.

Former l'intersection ordonnée de ces deux listes. Constanter que le plus petit d'entre eux est l'entier
60(donc 12 V 15 = 60), et qu'il est effectivement un diviseur de tous les entiers de cette liste.
"""

m12=[12*i for i in range(1,51)]

m15=[15*i for i in range(1,51)]

# On utilise set() pour l'intersection puis sorted() pour ordonner
m12Vm15 = sorted(set(m12) & set(m15))
print(m12Vm15)