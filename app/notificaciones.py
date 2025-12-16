from abc import ABC,abstractmethod

class Notificaciones(ABC):
    @abstractmethod
    def Enviar(self, nombre: str, mensaje: str) ->None:
        pass

class NotificacionesEmail(Notificaciones):
    def Enviar(self, nombre, mensaje) ->None:
        print(f"[EMAIL] Enviado a {nombre}: {mensaje}")

class NotificacionFactory:
    @staticmethod
    def crear_notificacion(tipo: str)-> Notificaciones:
        if tipo == "email":
            return NotificacionesEmail()
        else:
            raise ValueError(f"tipo de notificacion '{tipo}' no encontrada.")
        
def notificar_cliente(tipo_notificacion: str, destinatario: str, mensaje: str):
    notificador = NotificacionFactory.crear_notificacion(tipo_notificacion)
    notificador.Enviar(destinatario, mensaje)