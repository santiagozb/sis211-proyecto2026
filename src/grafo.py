"""Grafo de recomendaciones y transiciones musicales para el reproductor (v3)."""

from collections import deque
from typing import Dict, List, Optional, Set
from .dominio import Cancion


class DestinoInalcanzableError(Exception):
    """Excepción lanzada cuando no existe ruta o camino entre dos canciones (caso límite: destino inalcanzable)."""

    pass


class GrafoRecomendaciones:
    """Estructura de datos no lineal: Grafo dirigido de recomendaciones y afinidad musical.

    Utilizada en v3 para modelar relaciones muchos a muchos (M:N), caminos de transición
    entre canciones arbitrarias y ciclos de navegación musical que no pueden ser
    representados mediante listas (v1) ni árboles jerárquicos (v2).

    Diferencias explícitas frente a una estructura jerárquica (árbol):
    1. Ciclos: Una canción A puede recomendar a B, B a C, y C recomendar de vuelta a A.
    2. Múltiples padres (convergencia): Dos o más canciones distintas pueden recomendar la misma pista.
    3. Caminos entre pares: Búsqueda del camino de transición más corto entre cualquier par de canciones usando BFS.
    """

    def __init__(self):
        # Diccionario de adyacencia: codigo_cancion -> Set[codigo_cancion]
        self._adyacencias: Dict[str, Set[str]] = {}

    def agregar_cancion(self, cancion_o_codigo) -> None:
        """Registra una canción como vértice en el grafo si aún no existe."""
        codigo = (
            cancion_o_codigo.codigo
            if isinstance(cancion_o_codigo, Cancion)
            else str(cancion_o_codigo).strip()
        )
        if not codigo:
            raise ValueError("El código de la canción no puede estar vacío.")
        if codigo not in self._adyacencias:
            self._adyacencias[codigo] = set()

    def agregar_transicion(
        self, origen, destino, bidireccional: bool = False
    ) -> None:
        """Agrega una arista de recomendación o transición entre dos canciones.

        :param origen: Canción o código de la canción origen.
        :param destino: Canción o código de la canción destino recomendada.
        :param bidireccional: Si es True, la transición aplica en ambos sentidos.
        """
        cod_origen = (
            origen.codigo
            if isinstance(origen, Cancion)
            else str(origen).strip()
        )
        cod_destino = (
            destino.codigo
            if isinstance(destino, Cancion)
            else str(destino).strip()
        )

        if not cod_origen or not cod_destino:
            raise ValueError("Los códigos de canción no pueden ser vacíos.")

        self.agregar_cancion(cod_origen)
        self.agregar_cancion(cod_destino)

        self._adyacencias[cod_origen].add(cod_destino)
        if bidireccional:
            self._adyacencias[cod_destino].add(cod_origen)

    def recomendaciones_directas(self, cancion_o_codigo) -> List[str]:
        """Retorna la lista de códigos de canciones recomendadas directamente desde una canción.

        Lanza KeyError si la canción no existe en el grafo (caso límite: no encontrado).
        """
        codigo = (
            cancion_o_codigo.codigo
            if isinstance(cancion_o_codigo, Cancion)
            else str(cancion_o_codigo).strip()
        )
        if codigo not in self._adyacencias:
            raise KeyError(
                f"La canción '{codigo}' no está registrada en el grafo de recomendaciones."
            )
        return sorted(list(self._adyacencias[codigo]))

    def tiene_ciclo(self) -> bool:
        """Determina si el grafo contiene al menos un ciclo (demostración de no-árbol)."""
        visitados: Set[str] = set()
        en_pila_recursion: Set[str] = set()

        def _dfs_ciclo(nodo: str) -> bool:
            visitados.add(nodo)
            en_pila_recursion.add(nodo)

            for vecino in self._adyacencias.get(nodo, set()):
                if vecino not in visitados:
                    if _dfs_ciclo(vecino):
                        return True
                elif vecino in en_pila_recursion:
                    return True

            en_pila_recursion.remove(nodo)
            return False

        for vertice in self._adyacencias:
            if vertice not in visitados:
                if _dfs_ciclo(vertice):
                    return True
        return False

    def camino_transicion(self, origen, destino) -> List[str]:
        """Encuentra el camino de transición más corto (menor número de saltos) entre dos canciones usando BFS.

        Lanza KeyError si el origen o el destino no existen en el grafo (caso límite: no encontrado).
        Lanza DestinoInalcanzableError si no existe ninguna ruta que conecte origen con destino (caso límite: destino inalcanzable).

        :return: Lista ordenada de códigos de canciones que forman la ruta desde origen hasta destino (inclusivo).
        """
        cod_origen = (
            origen.codigo
            if isinstance(origen, Cancion)
            else str(origen).strip()
        )
        cod_destino = (
            destino.codigo
            if isinstance(destino, Cancion)
            else str(destino).strip()
        )

        if cod_origen not in self._adyacencias:
            raise KeyError(
                f"La canción de origen '{cod_origen}' no existe en el grafo."
            )
        if cod_destino not in self._adyacencias:
            raise KeyError(
                f"La canción de destino '{cod_destino}' no existe en el grafo."
            )

        if cod_origen == cod_destino:
            return [cod_origen]

        cola = deque([cod_origen])
        visitados = {cod_origen}
        predecesores: Dict[str, str] = {}

        encontrado = False
        while cola:
            actual = cola.popleft()
            if actual == cod_destino:
                encontrado = True
                break

            for vecino in sorted(self._adyacencias.get(actual, set())):
                if vecino not in visitados:
                    visitados.add(vecino)
                    predecesores[vecino] = actual
                    cola.append(vecino)

        if not encontrado:
            raise DestinoInalcanzableError(
                f"Destino inalcanzable: No existe camino de transición entre '{cod_origen}' y '{cod_destino}'."
            )

        # Reconstruir camino desde destino hacia origen
        camino = []
        paso: Optional[str] = cod_destino
        while paso is not None:
            camino.append(paso)
            paso = predecesores.get(paso)
        camino.reverse()
        return camino

    def esta_vacio(self) -> bool:
        """Indica si el grafo no tiene canciones (vértices)."""
        return len(self._adyacencias) == 0

    def cantidad_canciones(self) -> int:
        """Retorna la cantidad de vértices (canciones) en el grafo."""
        return len(self._adyacencias)

    def cantidad_transiciones(self) -> int:
        """Retorna la cantidad total de aristas dirigidas en el grafo."""
        return sum(len(vecinos) for vecinos in self._adyacencias.values())

    def __len__(self) -> int:
        return len(self._adyacencias)

    def __contains__(self, cancion_o_codigo) -> bool:
        codigo = (
            cancion_o_codigo.codigo
            if isinstance(cancion_o_codigo, Cancion)
            else str(cancion_o_codigo).strip()
        )
        return codigo in self._adyacencias

    def __repr__(self) -> str:
        return f"GrafoRecomendaciones(vertices={self.cantidad_canciones()}, aristas={self.cantidad_transiciones()})"
