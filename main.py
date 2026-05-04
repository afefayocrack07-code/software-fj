import logging

from entidades import Cliente
from servicios import ReservaSala
from servicios import AlquilerEquipo
from servicios import AsesoriaEspecializada
from reservas import Reserva

from excepciones import ClienteError
from excepciones import ServicioError
from excepciones import ReservaError


logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


clientes = []
reservas = []


print("\n===== SISTEMA SOFTWARE FJ =====\n")


# OPERACIÓN 1
try:
    cliente1 = Cliente("Alejandro", "alejo@gmail.com", "3001234567")
    clientes.append(cliente1)
    logging.info("Cliente registrado correctamente")
except ClienteError as e:
    logging.error(e)


# OPERACIÓN 2
try:
    cliente2 = Cliente("", "correoinvalido", "abc")
    clientes.append(cliente2)
except ClienteError as e:
    logging.error(f"Error cliente inválido: {e}")


# OPERACIÓN 3
try:
    servicio1 = ReservaSala("Sala Premium", 50000)
    logging.info("Servicio de sala creado")
except ServicioError as e:
    logging.error(e)


# OPERACIÓN 4
try:
    servicio2 = AlquilerEquipo("Computador Gamer", 80000)
    logging.info("Servicio de alquiler creado")
except ServicioError as e:
    logging.error(e)


# OPERACIÓN 5
try:
    servicio3 = AsesoriaEspecializada("Asesoría Python", 120000)
    logging.info("Servicio de asesoría creado")
except ServicioError as e:
    logging.error(e)


# OPERACIÓN 6
try:
    servicio_invalido = ReservaSala("Sala Incorrecta", -100)
except ServicioError as e:
    logging.error(f"Servicio inválido: {e}")


# OPERACIÓN 7
try:
    reserva1 = Reserva(cliente1, servicio1, 3)
    reservas.append(reserva1)

    print(reserva1.procesar_reserva())

    logging.info("Reserva exitosa")

except ReservaError as e:
    logging.error(e)


# OPERACIÓN 8
try:
    reserva2 = Reserva(cliente1, servicio2, 2)
    reservas.append(reserva2)

    print(reserva2.procesar_reserva())

    logging.info("Reserva de equipo exitosa")

except ReservaError as e:
    logging.error(e)


# OPERACIÓN 9
try:
    reserva3 = Reserva(cliente1, servicio3, 4)
    reservas.append(reserva3)

    print(reserva3.procesar_reserva())

    logging.info("Reserva asesoría exitosa")

except ReservaError as e:
    logging.error(e)


# OPERACIÓN 10
try:
    reserva_invalida = Reserva(cliente1, servicio1, -5)
    reservas.append(reserva_invalida)

except ReservaError as e:
    logging.error(f"Reserva inválida: {e}")


# TRY / EXCEPT / ELSE / FINALLY
try:
    numero = int("10")

except ValueError as e:
    logging.error(e)

else:
    logging.info("Conversión realizada correctamente")

finally:
    logging.info("Bloque finally ejecutado")


print("\nSistema ejecutado correctamente sin interrupciones")
