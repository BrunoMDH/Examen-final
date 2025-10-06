# 4. (2 ptos) Crear un programa usando decoradores para mostrar solo la hora
# y el minuto del momento que se usa el decorador
# Reglas:
# - Al ejecutar el decorador mostrará un mensaje: “El decorador está siendo
# ejecutado a las H con m minutos y S segundos”
# - Crear la función decorador adecuadamente que sumará los elementos de la
# función que pasará como parámetro de la función decoradora
# - Crear una función, por ejemplo: usando 6 números e indicar el mayor de
# todos ellos (o x números) para decorarla con la función anterior.
# - Usar la propiedad de N parámetros para la función a decorar usando sus key
# y values (**kwards) para usar más de 6 valores en la función (value_7 = 10,
# value_8 = 22, value_9=45) y visualizar los resultados usando el decorador
# implementado con un mínimo tres ejemplos.

from datetime import datetime

def decorador_tiempo_suma(func):
    def envoltura(*args, **kwargs):
        tiempo = datetime.now()
        print("El decorador está siendo ejecutado a las {} con {} minutos y {} segundos".format(tiempo.hour, tiempo.minute, tiempo.second))

        total = sum(args) + sum(kwargs.values())
        print("Suma de elementos: {}".format(total))
        func(*args, **kwargs)
    return envoltura

@decorador_tiempo_suma
def mayor(*args, **kwargs):
    todos = list(args) + list(kwargs.values())
    print("Mayor: {}".format(max(todos)))

#Ej 1
mayor(32, 2, 456, 125, 32, 63)

#Ej 2
mayor(value_1=23, value_2=9, value_3=17, value_4=45, value_5=4, value_6=6, value_7=10, value_8=22, value_9=45)


#Ej 3
mayor(73, 2, 65, value_7=212, value_8=74)
