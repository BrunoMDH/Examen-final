# 3. (2 ptos) Crear un decorador conteo.
# Reglas:
# - El decorador retornará la cantidad de parámetros que hayas usado en la
# función y que a su vez evaluará que deba ser mayor que 1 para procesar esta
# lógica, caso contrario indicarlo con un mensaje respectivamente al usuario.
# - Al final de la función decorada indicará mediante un mensaje que la función
# fue ejecutada exitosamente.
# - La función que vas a crear va a capturar, la edad, nombre de un alumno, la
# hora y el minuto en que fue registrado (usar la librería correspondiente de
# tiempo)
# Mostrando un mensaje siguiente: “Pedro de 30 años ha sido registrado a las
# 16 horas con 20 minutos”
# - La función que será decorada también estará pasando 4 notas que calculará
# la media del estudiante.

from datetime import datetime

def conteo(funcion):
    def envoltura(*args):
        if len(args) <= 1:
            print("Se necesita más de un parámetro")
            return
        print("Cantidad de parámetros usados: {}".format(args))
        funcion(*args)
        print("La función fue ejecutada exitosamente")
    return envoltura

@conteo
def registrar_alumno(nombre, edad, hora, minuto, nota_1, nota_2, nota_3, nota_4):
    promedio = (nota_1 + nota_2 + nota_3 + nota_4) / 4
    print("{} de {} años ha sido registrado a las {} horas con {} minutos.".format(nombre, edad, hora, minuto))
    print("Promedio del estudiante: {}".format(promedio))

tiempo = datetime.now()
registrar_alumno("Bruno", 21, tiempo.hour, tiempo.minute, 18, 12, 15, 20)