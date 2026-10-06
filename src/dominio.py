"""Dominio del proyecto: Playlist tipo reproductor.

Define la entidad principal (Cancion / Pista musical).
"""


class Cancion:
    """Representa una pista musical dentro del reproductor."""

    def __init__(self, codigo: str, titulo: str, artista: str, duracion: int):
        """Inicializa una canción.

        :param codigo: Identificador único de la canción (ej. 'C01').
        :param titulo: Título de la pista musical.
        :param artista: Intérprete o agrupación musical.
        :param duracion: Duración de la canción en segundos (entero positivo).
        """
        if not codigo or not isinstance(codigo, str):
            raise ValueError("El código debe ser una cadena no vacía.")
        if not titulo or not isinstance(titulo, str):
            raise ValueError("El título debe ser una cadena no vacía.")
        if not artista or not isinstance(artista, str):
            raise ValueError("El artista debe ser una cadena no vacía.")
        if not isinstance(duracion, (int, float)) or duracion <= 0:
            raise ValueError("La duración debe ser un número positivo de segundos.")

        self.codigo = codigo.strip()
        self.titulo = titulo.strip()
        self.artista = artista.strip()
        self.duracion = int(duracion)

    def duracion_formateada(self) -> str:
        """Retorna la duración en formato mm:ss."""
        minutos = self.duracion // 60
        segundos = self.duracion % 60
        return f"{minutos}:{segundos:02d}"

    def __str__(self) -> str:
        return f"[{self.codigo}] {self.titulo} - {self.artista} ({self.duracion_formateada()})"

    def __repr__(self) -> str:
        return (
            f"Cancion(codigo={self.codigo!r}, titulo={self.titulo!r}, "
            f"artista={self.artista!r}, duracion={self.duracion})"
        )

    def __eq__(self, otro: object) -> bool:
        if not isinstance(otro, Cancion):
            return False
        return self.codigo == otro.codigo

    def __hash__(self) -> int:
        return hash(self.codigo)


# Alias para mantener compatibilidad con la plantilla inicial
Entidad = Cancion
