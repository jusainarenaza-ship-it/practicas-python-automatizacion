"""
Ejercicio: Hipótesis de Collatz (Secuencia matemática hasta llegar a 1)
Conceptos practicados: Bucles while, división entera (//), operador módulo (%) y contadores.
"""

c0 = int(input("Ingresa un número natural: "))
pasos = 0

while c0 != 1:
    if c0 % 2 == 0:
        c0 = c0 // 2
    else:
        c0 = 3 * c0 + 1
    
    print(c0)
    pasos += 1

print("pasos =", pasos)
