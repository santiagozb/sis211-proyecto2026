"""Árbol Binario de Búsqueda (BST) para indexación y consulta alfabética de canciones."""

from typing import List, Optional
from .dominio import Cancion


class NodoBST:
    """Nodo individual dentro del Árbol Binario de Búsqueda (BST)."""

    def __init__(self, cancion: Cancion):
        self.cancion: Cancion = cancion
        self.clave: str = cancion.titulo.strip().lower()
        self.izquierdo: Optional["NodoBST"] = None
        self.derecho: Optional["NodoBST"] = None

    def __repr__(self) -> str:
        return f"NodoBST(cancion={self.cancion!r})"


class ArbolBST:
    """Estructura de datos jerárquica no lineal: Árbol Binario de Búsqueda (BST).

    Utilizada en v2 para ordenar las canciones por su título, permitiendo:
    1. Recorrido in-order: listar canciones en orden alfabético estricto (A-Z).
    2. Consulta por rango: filtrar títulos que caen en un intervalo [inicio, fin] o entre letras.
    3. Búsqueda por título: localización en tiempo promedio O(log n).
    """

    def __init__(self):
        self.raiz: Optional[NodoBST] = None
        self._tamano: int = 0

    def insertar(self, cancion: Cancion) -> None:
        """Inserta una canción en el árbol según su título (orden alfabético insensible a mayúsculas).

        Lanza TypeError si no es instancia de Cancion.
        """
        if not isinstance(cancion, Cancion):
            raise TypeError("El elemento a insertar debe ser una instancia de Cancion.")

        clave = cancion.titulo.strip().lower()
        if self.raiz is None:
            self.raiz = NodoBST(cancion)
            self._tamano += 1
            return

        nodo_actual = self.raiz
        while True:
            if clave < nodo_actual.clave:
                if nodo_actual.izquierdo is None:
                    nodo_actual.izquierdo = NodoBST(cancion)
                    self._tamano += 1
                    break
                nodo_actual = nodo_actual.izquierdo
            else:
                if nodo_actual.derecho is None:
                    nodo_actual.derecho = NodoBST(cancion)
                    self._tamano += 1
                    break
                nodo_actual = nodo_actual.derecho

    def buscar(self, titulo: str) -> Cancion:
        """Busca una canción por su título exacto (case-insensitive).

        Lanza KeyError si la canción no existe en el árbol (caso límite: no encontrado).
        """
        if not titulo or not isinstance(titulo, str):
            raise ValueError("El título de búsqueda debe ser una cadena no vacía.")

        clave_busqueda = titulo.strip().lower()
        actual = self.raiz
        while actual is not None:
            if clave_busqueda == actual.clave:
                return actual.cancion
            elif clave_busqueda < actual.clave:
                actual = actual.izquierdo
            else:
                actual = actual.derecho

        raise KeyError(
            f"Canción no encontrada: no existe ninguna pista con el título '{titulo}' en el árbol."
        )

    def contiene(self, titulo: str) -> bool:
        """Verifica si una canción con el título especificado existe en el árbol."""
        try:
            self.buscar(titulo)
            return True
        except (KeyError, ValueError):
            return False

    def recorrido_inorden(self) -> List[Cancion]:
        """Realiza un recorrido in-order (izquierdo, raíz, derecho).

        Retorna todas las canciones ordenadas alfabéticamente por título de la A a la Z.
        Si el árbol está vacío, retorna una lista vacía [] (caso límite: vacío).
        """
        resultado: List[Cancion] = []

        def _inorden(nodo: Optional[NodoBST]):
            if nodo is not None:
                _inorden(nodo.izquierdo)
                resultado.append(nodo.cancion)
                _inorden(nodo.derecho)

        _inorden(self.raiz)
        return resultado

    def buscar_por_rango(self, titulo_inicio: str, titulo_fin: str) -> List[Cancion]:
        """Retorna las canciones cuyos títulos caen en el intervalo alfabético [titulo_inicio, titulo_fin].

        Soporta rangos por títulos completos o por letras iniciales (ej. 'B' a 'I').
        Aprovecha la propiedad del BST para podar ramas fuera del rango de búsqueda.
        Si no hay canciones en ese rango o el árbol está vacío, retorna una lista vacía [].
        """
        if not titulo_inicio or not titulo_fin:
            raise ValueError("Los límites de rango deben ser cadenas no vacías.")

        inicio = titulo_inicio.strip().lower()
        fin = titulo_fin.strip().lower()

        if inicio > fin:
            inicio, fin = fin, inicio

        resultado: List[Cancion] = []

        def _en_rango(clave: str) -> bool:
            mayor_o_igual = (clave >= inicio) or clave.startswith(inicio)
            menor_o_igual = (clave <= fin) or clave.startswith(fin)
            return mayor_o_igual and menor_o_igual

        def _rango(nodo: Optional[NodoBST]):
            if nodo is None:
                return

            # Explorar izquierda si la clave actual es mayor que 'inicio' o tiene el mismo prefijo
            if (nodo.clave > inicio) or nodo.clave.startswith(inicio):
                _rango(nodo.izquierdo)

            # Incluir si está en el rango
            if _en_rango(nodo.clave):
                resultado.append(nodo.cancion)

            # Explorar derecha si la clave actual es menor que 'fin' o tiene el mismo prefijo
            if (nodo.clave < fin) or nodo.clave.startswith(fin):
                _rango(nodo.derecho)

        _rango(self.raiz)
        return resultado

    def esta_vacio(self) -> bool:
        """Indica si el árbol no tiene canciones."""
        return self.raiz is None

    def cantidad(self) -> int:
        """Retorna el número total de nodos en el árbol."""
        return self._tamano

    def __len__(self) -> int:
        return self._tamano

    def __repr__(self) -> str:
        return f"ArbolBST(total_nodos={self._tamano})"
