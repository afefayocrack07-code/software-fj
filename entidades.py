from abc import ABC, abstractmethod
from excepciones import ClienteError


class Entidad(ABC):

    @abstractmethod
    def mostrar_informacion(self):
        pass


class Cliente(Entidad):

    def __init__(self, nombre, correo, telefono):

        if not nombre.strip():
            raise ClienteError("El nombre del cliente no puede estar vacío")

        if "@" not in correo:
            raise ClienteError("Correo electrónico inválido")

        if not telefono.isdigit():
            raise ClienteError("El teléfono solo debe contener números")

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    def get_telefono(self):
        return self.__telefono

    def mostrar_informacion(self):
        return f"Cliente: {self.__nombre} - {self.__correo}"  