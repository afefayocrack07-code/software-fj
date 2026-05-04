from excepciones import ReservaError


class Reserva:

    def __init__(self, cliente, servicio, horas):

        if horas <= 0:
            raise ReservaError("Las horas deben ser mayores a cero")

        self.cliente = cliente
        self.servicio = servicio
        self.horas = horas
        self.estado = "Pendiente"

    def confirmar_reserva(self):
        self.estado = "Confirmada"

    def cancelar_reserva(self):
        self.estado = "Cancelada"

    def procesar_reserva(self):

        try:
            costo = self.servicio.calcular_costo(self.horas)
            self.confirmar_reserva()

            return f"Reserva confirmada para {self.cliente.get_nombre()} - Total: ${costo}"

        except Exception as e:
            raise ReservaError("Error al procesar la reserva") from e