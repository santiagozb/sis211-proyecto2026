"""Catálogo de canciones basado en Tabla Hash (diccionario)."""

from typing import Dict, List, Optional
from .dominio import Cancion


class CatalogoCanciones:
    """Estructura de datos basada en Tabla Hash (diccionario interno)
    para el almacenamiento, indexación y búsqueda O(1) de canciones por código.
    """

    def __init__(self):
        self._tabla: Dict[str, Cancion] = {}

    def registrar(self, cancion: Cancion) -> None:
        """Registra una nueva canción en el catálogo.

        Lanza TypeError si no es una instancia de Cancion.
        Lanza ValueError si ya existe una canción con el mismo código (caso límite: duplicado).
        """
        if not isinstance(cancion, Cancion):
            raise TypeError("El elemento debe ser una instancia de la clase Cancion.")
        if cancion.codigo in self._tabla:
            raise ValueError(
                f"Canción duplicada: ya existe una canción registrada con el código '{cancion.codigo}'."
            )
        self._tabla[cancion.codigo] = cancion

    def buscar(self, codigo: str) -> Cancion:
        """Busca y retorna una canción por su código único.

        Lanza KeyError si la canción no existe en el catálogo (caso límite: no encontrado).
        """
        codigo_limpio = str(codigo).strip()
        if codigo_limpio not in self._tabla:
            raise KeyError(
                f"Canción no encontrada: no existe ninguna pista registrada con el código '{codigo}'."
            )
        return self._tabla[codigo_limpio]

    def obtener_seguro(self, codigo: str) -> Optional[Cancion]:
        """Retorna la canción si existe o None si no se encuentra."""
        return self._tabla.get(str(codigo).strip())

    def contiene(self, codigo: str) -> bool:
        """Verifica en tiempo O(1) si existe una canción con dicho código."""
        return str(codigo).strip() in self._tabla

    def eliminar(self, codigo: str) -> Cancion:
        """Elimina una canción del catálogo por su código.

        Lanza KeyError si el código no se encuentra.
        """
        codigo_limpio = str(codigo).strip()
        if codigo_limpio not in self._tabla:
            raise KeyError(
                f"No se puede eliminar: el código '{codigo}' no existe en el catálogo."
            )
        return self._tabla.pop(codigo_limpio)

    def cantidad(self) -> int:
        """Retorna el total de canciones en el catálogo."""
        return len(self._tabla)

    def listar_todas(self) -> List[Cancion]:
        """Retorna una lista con todas las canciones registradas."""
        return list(self._tabla.values())

    def esta_vacio(self) -> bool:
        """Indica si el catálogo no tiene canciones registradas."""
        return len(self._tabla) == 0

    def __len__(self) -> int:
        return len(self._tabla)

    def __contains__(self, codigo: str) -> bool:
        return self.contiene(codigo)

    def __repr__(self) -> str:
        return f"CatalogoCanciones(total={len(self._tabla)})"
