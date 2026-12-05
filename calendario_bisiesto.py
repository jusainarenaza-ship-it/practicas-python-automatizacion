"""
Ejercicio: Determinar si un año es bisiesto o común (Calendario Gregoriano)
Conceptos practicados: Operador módulo (%), condicionales encadenados (if-elif-else).
"""

year = int(input("Introduce un año: "))

if year < 1582:
    print("No dentro del período del calendario Gregoriano")
elif year % 4 != 0:
    print("Año Común")
elif year % 100 != 0:
    print("Año Bisiesto")
elif year % 400 != 0:
    print("Año Común")
else:
    print("Año Bisiesto")
