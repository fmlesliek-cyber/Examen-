#Realizar lista que de 10 numeros, ingresado por el teclado, luego crear otra lista
#la nueva lista debe contener solo numeros mayores a 15.
#Imprimir lista original y lista nueva.
#Usar funcion para capturar los valores de la lista.

def capturar_numeros(cantidad):
    numeros = []
    for i in range(cantidad):
        numero = int(input(f"Ingrese el numero {i+1}: "))
        numeros.append(numero)
    return numeros
def filtrar_mayores_a_15(numeros):
    return [num for num in numeros if num > 15]

# Capturar 10 numeros
lista_original = capturar_numeros(10)

# Filtrar numeros mayores a 15
lista_filtrada = filtrar_mayores_a_15(lista_original)

# Imprimir ambas listas
print("Lista original:", lista_original)
print("Lista de numeros mayores a 15:", lista_filtrada)

