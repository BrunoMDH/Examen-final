# 1. Escriba un programa donde tendrá los siguientes requisitos (4 ptos):
# Reglas:
#
# • Clase base Persona
# o Atributos: nombre, edad, nacionalidad="peruana", saldo=0.0.
# o Métodos para esta clase:
# ▪ actualizar_nombre(nombre) y actualizar_edad(edad)
# (validar edad > 0).
# ▪ cumplir_anios() (incrementa edad en 1).
# ▪ mostrar_saldo() (imprime el saldo actual).
# ▪ transferir(destino, monto) (si no hay fondos
# suficientes, imprimir “Saldo insuficiente”; si hay,
# basarse en self y acreditar a destino).
# • Crear la clase que hereda: Empleado(Persona)
# o Atributo adicional: sueldo (float).
# o Métodos para esta clase:
# ▪ aumento_sueldo(porcentaje=0.30) (incrementa el
# sueldo en 30% por defecto).
# ▪ prediccion(anio_objetivo, edad_param=None)
# ▪ Retorna el mensaje: “En el año XXXX tendrá
# XX años”.
# ▪ Si edad_param se pasa y es menor que
# self.edad, imprimir “No es posible realizar la
# operación” y no calcular.
#
# • Pruebas mínimas
# o Instanciar al menos dos Empleado.
# o Aplicar aumento_sueldo 2 veces y mostrar el sueldo
# incrementado.
# o Realizar una transferencia entre ambos empleados y mostrar
# saldos antes y después de ambos
#
# o Probar un caso de saldo insuficiente.
# o Usar prediccion(...) con y sin edad_param inválido.

class Persona:
    nombre = ""
    edad = 0
    nacionalidad = "peruana"
    saldo = 0.0

    def actualizar_nombre(self, nuevo_nombre):
        self.nombre = nuevo_nombre

    def actualizar_edad(self, nueva_edad):
        if nueva_edad > 0:
            self.edad = nueva_edad

    def cumplir_anios(self):
        self.edad += 1

    def mostrar_saldo(self):
        print("{} tiene S/{}".format(self.nombre, self.saldo))

    def transferir(self, destino, monto):
        if self.saldo >= monto:
            self.saldo -= monto
            destino.saldo += monto
            print("Transferencia de {} a {}".format(self.nombre, destino.nombre))
        else:
            print("Saldo insuficiente")


class Empleado(Persona):
    sueldo = 0.0

    def aumento_sueldo(self, porcentaje = 0.30):
        self.sueldo += self.sueldo * porcentaje

    def prediccion(self, anio_objetivo, edad_param = None):
        from datetime import date
        anio_actual = date.today().year
        if edad_param is not None and edad_param < self.edad:
            print("No es posible realizar la operación")
            return
        edad_final = (edad_param or self.edad) + (anio_objetivo - anio_actual)
        print("En el año {} tendrá {} años".format(anio_objetivo, edad_final))


# Pruebas mínimas
e1 = Empleado()
e2 = Empleado()

e1.actualizar_nombre("Nicolas")
e1.actualizar_edad(22)
e1.saldo = 534
e1.sueldo = 1600

e2.actualizar_nombre("Bruno")
e2.actualizar_edad(21)
e2.saldo = 152
e2.sueldo = 2150

# Aumentos de sueldo
e1.aumento_sueldo()
e1.aumento_sueldo()
print("Sueldo final de {}: {}".format(e1.nombre, e1.sueldo))

# transferencia válida
e1.mostrar_saldo()
e2.mostrar_saldo()
e1.transferir(e2, 252)
e1.mostrar_saldo()
e2.mostrar_saldo()

# Saldo insuficiente
e2.transferir(e1, 1000)

# Predicciones
e1.prediccion(2030)
e1.prediccion(2030, edad_param=20)

