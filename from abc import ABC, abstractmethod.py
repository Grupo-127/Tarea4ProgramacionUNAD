from abc import ABC, abstractmethod
import datetime

# ===================== LOG =====================
def registrar_log(mensaje):
    with open("logs.txt", "a") as archivo:
        archivo.write(f"{datetime.datetime.now()} - {mensaje}\n")


# ===================== EXCEPCIONES =====================
class ErrorSistema(Exception):
    pass

class ErrorValidacion(ErrorSistema):
    pass

class ErrorReserva(ErrorSistema):
    pass


# ===================== CLASE ABSTRACTA =====================
class Servicio(ABC):

    @abstractmethod
    def calcular_costo(self, descuento=0, impuesto=0):
        pass

    @abstractmethod
    def descripcion(self):
        pass


# ===================== CLIENTE =====================
class Cliente:
    def __init__(self, nombre, edad):
        try:
            if not nombre or not nombre.strip():
                raise ErrorValidacion("Nombre inválido")
            if edad <= 0:
                raise ErrorValidacion("Edad inválida")

            self.__nombre = nombre
            self.__edad = edad

        except ErrorValidacion as e:
            registrar_log(e)
            raise

    def get_nombre(self):
        return self.__nombre


# ===================== SERVICIOS =====================
class ReservaSala(Servicio):
    def __init__(self, horas):
        if horas <= 0:
            raise ErrorValidacion("Horas inválidas")
        self.horas = horas

    def calcular_costo(self, descuento=0, impuesto=0):
        costo = self.horas * 50
        costo -= costo * descuento
        costo += costo * impuesto
        return costo

    def descripcion(self):
        return "Reserva de sala"


class AlquilerEquipo(Servicio):
    def __init__(self, dias):
        if dias <= 0:
            raise ErrorValidacion("Días inválidos")
        self.dias = dias

    def calcular_costo(self, descuento=0, impuesto=0):
        costo = self.dias * 30
        costo -= costo * descuento
        costo += costo * impuesto
        return costo

    def descripcion(self):
        return "Alquiler de equipo"


class Asesoria(Servicio):
    def __init__(self, horas):
        if horas <= 0:
            raise ErrorValidacion("Horas inválidas")
        self.horas = horas

    def calcular_costo(self, descuento=0, impuesto=0):
        costo = self.horas * 100
        costo -= costo * descuento
        costo += costo * impuesto
        return costo

    def descripcion(self):
        return "Asesoría especializada"


# ===================== RESERVA =====================
class Reserva:
    def __init__(self, cliente, servicio):
        if not isinstance(cliente, Cliente):
            raise ErrorReserva("Cliente inválido")
        if not isinstance(servicio, Servicio):
            raise ErrorReserva("Servicio inválido")

        self.cliente = cliente
        self.servicio = servicio
        self.estado = "Pendiente"

    def confirmar(self):
        try:
            costo = self.servicio.calcular_costo(impuesto=0.19)
            self.estado = "Confirmada"
            print(f"✔ Reserva confirmada para {self.cliente.get_nombre()} | Costo: {costo}")

        except Exception as e:
            registrar_log(f"Error al confirmar: {e}")

    def cancelar(self):
        try:
            if self.estado == "Confirmada":
                self.estado = "Cancelada"
                print("⚠ Reserva cancelada")
            else:
                raise ErrorReserva("No se puede cancelar una reserva no confirmada")

        except Exception as e:
            registrar_log(e)

    def mostrar(self):
        print(f"Cliente: {self.cliente.get_nombre()} | Servicio: {self.servicio.descripcion()} | Estado: {self.estado}")


# ===================== SIMULACIÓN =====================
def simulacion():
    operaciones = []

    try:
        # ✔ Casos válidos
        c1 = Cliente("Juan", 25)
        s1 = ReservaSala(2)
        r1 = Reserva(c1, s1)
        r1.confirmar()
        operaciones.append(r1)

        c2 = Cliente("Ana", 30)
        s2 = AlquilerEquipo(3)
        r2 = Reserva(c2, s2)
        r2.confirmar()
        operaciones.append(r2)

        c3 = Cliente("Luis", 40)
        s3 = Asesoria(1)
        r3 = Reserva(c3, s3)
        r3.confirmar()
        operaciones.append(r3)

        # ❌ Casos inválidos
        try:
            Cliente("", -5)
        except Exception:
            pass

        try:
            ReservaSala(-2)
        except Exception:
            pass

        try:
            r4 = Reserva("NoCliente", s1)
        except Exception as e:
            registrar_log(e)

        # Más operaciones
        for i in range(5):
            try:
                c = Cliente(f"Cliente{i}", i + 20)
                s = ReservaSala(i + 1)
                r = Reserva(c, s)
                r.confirmar()
                operaciones.append(r)
            except Exception as e:
                registrar_log(e)

        # Cancelación incorrecta
        r_temp = Reserva(c1, s1)
        r_temp.cancelar()

    except Exception as e:
        registrar_log(f"Error general: {e}")

    finally:
        print("\n--- RESUMEN ---")
        for op in operaciones:
            op.mostrar()


# ===================== EJECUCIÓN =====================
if __name__ == "__main__":
    simulacion()