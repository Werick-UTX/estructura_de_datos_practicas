"""Modelos de la biblioteca."""


class Libro:
    def __init__(self, id_libro, titulo):
        self.id_libro = id_libro
        self.titulo = titulo

    def __str__(self):
        return f"[{self.id_libro}] {self.titulo}"


class Solicitud:
    def __init__(self, usuario, id_libro, prioridad):
        self.usuario = usuario
        self.id_libro = id_libro
        self.prioridad = prioridad      # 1 = docente, 2 = posgrado, 3 = general

    def __str__(self):
        return f"{self.usuario} pide el libro {self.id_libro} (prioridad {self.prioridad})"


class Prestamo:
    def __init__(self, id_prestamo, usuario, libro, prioridad, atendido_por):
        self.id_prestamo = id_prestamo
        self.usuario = usuario
        self.libro = libro
        self.prioridad = prioridad
        self.atendido_por = atendido_por

    def __str__(self):
        return (f"Préstamo #{self.id_prestamo} | {self.usuario} | {self.libro.titulo} | "
                f"prioridad {self.prioridad} | atendió {self.atendido_por}")
