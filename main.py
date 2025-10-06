from ejercicio_final_02 import (crear_lista_num_aleatorio, num_no_repetidos, ordenar_lista, mayor_num_par)

#Caso 1
try:
    lista1 = crear_lista_num_aleatorio(10, 2)
    unico1 = num_no_repetidos(lista1)
    print("No repetidos: {}".format(unico1))

    descendente1, ascendente1 = ordenar_lista(unico1)
    print("Descendente: {}".format(descendente1))
    print("Ascendente: {}".format(ascendente1))

    mp1 = mayor_num_par(unico1)
    print("Mayor par: {}".format(mp1))

except (TypeError, ValueError, IndexError) as error:
    print("Error en caso 1: {}".format(error))

print()

#Caso 2
try:
    lista2 = crear_lista_num_aleatorio(5, 10)
    unico2 = num_no_repetidos(lista2)
    print("No repetidos: {}".format(unico2))

    descendente2, ascendente2 = ordenar_lista(unico2)
    print("Descendente: {}".format(descendente2))
    print("Ascendente: {}".format(ascendente2))

    mp2 = mayor_num_par(unico2)
    print("Mayor par: {}".format(mp2))

except (TypeError, ValueError, IndexError) as error:
    print("Error en caso 2: {}".format(error))

print()

