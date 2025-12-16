from abc import ABC, abstractmethod
from app.models import Cliente
class FormatoReportes(ABC):
    @abstractmethod
    def reportar(self, datos: list):
        pass

class PDF(FormatoReportes):
    def reportar(self, datos: list):
        print("exportando a pdf")
        for d in datos:
            print(f"{d}")

class excel(FormatoReportes):
    def reportar(self, datos: list):
        print("exportando a excel")
        for d in datos:
            print(f"{d}")

class Reportes:
    def __init__(self, formato: FormatoReportes):
        self.formato = formato

    def generar(self):
        datos = self.obtener_datos()
        self.formato.reportar(datos)

    def obtener_datos(self)-> list:
        return []
class ReportePorCliente(Reportes):
    def obtener_datos(self):
        Clientes = Cliente.query.all()
        return [F"{c.nombre} {c.apellido}" for c in Clientes]
