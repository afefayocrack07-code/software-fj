from abc import ABC, abstractmethod
from excepciones import ServicioError


class Servicio(ABC):

    def __init__(self, nombre, costo_base):

        if costo_base <= 0:
            raise ServicioError("El costo base debe ser mayor que cero")

        self.nombre = nombre
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, horas=1, descuento=0):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass


class ReservaSala(Servicio):

    def calcular_costo(self, horas=1, descuento=0):

        total = (self.costo_base * horas) - descuento

        if total < 0:
            raise ServicioError("El costo no puede ser negativo")

        return total

    def describir_servicio(self):
        return f"Reserva de sala por {self.costo_base} por hora"


class AlquilerEquipo(Servicio):

    def calcular_costo(self, horas=1, descuento=0):

        impuesto = self.costo_base * 0.19
        total = (self.costo_base + impuesto) * horas - descuento

        return total

    def describir_servicio(self):
        return "Alquiler de equipo tecnológico"


class AsesoriaEspecializada(Servicio):

    def calcular_costo(self, horas=1, descuento=0):

        total = (self.costo_base * horas * 1.10) - descuento

        return total

    def describir_servicio(self):
        return "Servicio de asesoría especializada"