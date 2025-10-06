# 2. Utilizar el concepto de módulo necesariamente. Y escribir un programa para el
# manejo de listas el cuál cumplirá los siguientes requerimientos (2 ptos):
# Reglas:
# - Crear una función que le permitirá almacenar X números aleatorios en
# una lista y finalmente los imprimirá por consola al llamar la función. X
# solo puede ser entero. No otro tipo de dato. Y también un índice
# existente en la lista (usar para esto excepciones)
# - Crear una función que le permita almacenar los números no repetidos de
# la lista anterior, la función retornará este valor para que pueda ser
# impreso por consola.
# - Crear una función donde se creará una lista para ordenar de mayor a
# menor la lista que se creó en el ítem anterior (número no repetidos) y
# otra lista para ordenarlas de menor a mayor, retornar este valor e
# imprimirlos por consola.
# - Crear una función para indicar cuál es el mayor número par de la lista
# (lista de la regla 2), retornar este valor e imprimirlo por consola.
# - Crear el archivo main.py, donde solo llamarás las anteriores funciones que
# se encontrarán alojadas en un módulo (probarlo para dos casos mínimo)

import random

def crear_lista_num_aleatorio(x, idx):
    if not isinstance(x, int):
        raise TypeError("X debe ser entero")
    if x <= 0:
        raise ValueError("X debe ser > 0")

    lista = [random.randint(0, 100) for _ in range(x)]
    try:
        elemento = lista[idx]
    except IndexError:
        raise IndexError("Índice no está en el rango")
    print("Lista: {}".format(lista))
    print("Elemento en {}: {}".format(idx, elemento))
    return lista


def num_no_repetidos(lista):
    resultado = []
    for n in lista:
        if n not in resultado:
            resultado.append(n)
    return resultado


def ordenar_lista(lista_unico):
    descendente = sorted(lista_unico, reverse=True)
    ascendente = sorted(lista_unico)
    return descendente, ascendente


def mayor_num_par(lista_unico):
    mayor = None
    for n in lista_unico:
        if n % 2 == 0:
            if (mayor is None) or (n > mayor):
                mayor = n
    return mayor