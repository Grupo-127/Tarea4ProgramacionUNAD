# excepciones.py

class ErrorSistema(Exception):
    """Clase base para errores del sistema"""
    pass


class ClienteInvalidoError(ErrorSistema):
    """Error cuando los datos del cliente no son válidos"""
    pass


class ServicioError(ErrorSistema):
    """Error relacionado con servicios"""
    pass


class ReservaError(ErrorSistema):
    """Error en reservas"""
    pass