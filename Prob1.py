"""
Cree un proyecto en Python donde cree un arreglo de int de un tamaño indicado por el usuario y se llene 
con números aleatorios de entre 2 a 4 cifras. Cree una función recursiva que indique el promedio entre el 
máximo y mínimo valor del arreglo tal que sean múltiplos de 3.

Por ejemplo si se tiene [5, 6, 10, 9, 12, 14] -> resultado = (12+6)/2 = 9

"""

def alter (lista, i, mayor, menor):
    if i ==  len(lista):
        return mayor, menor
    
    if lista[i] %3 ==0:

        if lista[i]> mayor:
            mayor = lista[i]


        if lista[i] < menor:
            menor = lista[i]
    
    return alter(lista, i+1,mayor,menor)

n=int(input("Coloque el tamaño para la tabla: "))

arreglo=[]

for i in range(n):
    num = int(input("Ingrese número: "))
    arreglo.append(num)

print("Su arreglo es:", arreglo)

mayor, menor = alter(arreglo, 0, 0, 99999)

promedio = (mayor + menor) / 2

print("Mayor múltiplo de 3:", mayor)
print("Menor múltiplo de 3:", menor)
print("Promedio:", promedio)