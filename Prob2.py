"""
Hacer una función recursiva en Python que pedirá una lista, una posición inicial PI,
 una posición final PF y retornará la suma de los N números entre esas posiciones.

Por ejemplo [2,4,6,3] , PI = 2, PF=3  -> Resultado = 4+6=10

"""

def posicion(lista, PI, PF):

    if PI > PF:
        return 0
    
    return lista[PI] + posicion(lista,PI+1, PF)

lista=[2,4,6,3]

PI=int(input("Posicion inicial: PI---->"))-1
PF=int(input("Posicion final: PF---->"))-1

print("La suma es----->", posicion(lista,PI, PF))