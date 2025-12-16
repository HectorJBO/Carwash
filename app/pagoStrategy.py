from abc import ABC, abstractmethod

class EstrategiaDescuento(ABC):
    @abstractmethod
    def aplicar_descuento(self, monto: float) -> float:
        pass

class SinDescuento(EstrategiaDescuento):
    def aplicar_descuento(self, monto: float) -> float:
        return monto

class DescuentoClienteFrecuente(EstrategiaDescuento):
    def aplicar_descuento(self, monto: float) -> float:
        return monto * 0.90 

class DescuentoPromocional(EstrategiaDescuento):
    def aplicar_descuento(self, monto: float) -> float:
        return monto * 0.80
    
class CalculadoraDescuento:
    def __init__(self, estrategia: EstrategiaDescuento):
        self.estrategia = estrategia

    def establecer_estrategia(self, nueva_estrategia: EstrategiaDescuento):
        self.estrategia = nueva_estrategia

    def calcular_total(self, monto: float) -> float:
        return self.estrategia.aplicar_descuento(monto)
