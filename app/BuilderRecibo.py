from abc import ABC, abstractmethod

class ReciboLavado:
    def __init__(self):
        self.partes = []

    def agregar_partes(self, parte: str):
            self.partes.append(parte)

    def mostrar(self):
            return "\n".join(self.partes)
        
class ReciboBUilder(ABC):
    @abstractmethod
    def agregar_encabezado(self):
        pass

    @abstractmethod
    def agregar_detalles_servicio(self):
        pass

    @abstractmethod
    def agregar_descuento(self):
        pass

    @abstractmethod
    def agregar_pie_pagina(self):
        pass

    @abstractmethod
    def obtener_recibo(self):
        pass

class ReciboBasico(ReciboBUilder):
    def __init__(self):
        self.recibo = ReciboLavado()

    def agregar_encabezado(self):
        self.recibo.agregar_partes(" CARWASH ")

    def agregar_detalles_servicio(self, servicio, precio):
        self.recibo.agregar_partes(f"servicio: {servicio}")
        self.recibo.agregar_partes(f"precio: {precio: .2f}")

    def agregar_descuento(self, descuento):
         if descuento > 0:
              self.recibo.agregar_partes(f"descuento incluido: C${descuento: .2f}")

    def agregar_pie_pagina(self):
         self.recibo.agregar_partes("gracias por su preferencia.")

    def obtener_recibo(self):
        return self.recibo
    
class DirectorRecibo:
     def __init__(self, builder: ReciboBUilder):
          self.builder = builder

     def construir_recibo(self, servicio, precio, descuento=0):
          self.builder.agregar_encabezado()
          self.builder.agregar_detalles_servicio(servicio, precio)
          self.builder.agregar_descuento(descuento)
          self.builder.agregar_pie_pagina()
          return self.builder.obtener_recibo()