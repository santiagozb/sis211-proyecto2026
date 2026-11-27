"""Reproductor de música que coordina Catálogo (Hash), Cola (FIFO), Historial (LIFO), BST (Jerárquica) y Grafo (Red de recomendaciones)."""

from typing import List, Optional
from .dominio import Cancion
from .estructuras import Pila, Cola
from .catalogo import CatalogoCanciones
from .arbol_bst import ArbolBST
from .grafo import GrafoRecomendaciones, DestinoInalcanzableError


class Reproductor:
    """Controlador central del reproductor musical.

    Integra:
    - CatalogoCanciones (Tabla Hash - v1): acceso rápido O(1) al repertorio y control de duplicados.
    - Cola (FIFO - v1): canciones pendientes por reproducir ("Siguiente / Up Next").
    - Pila (LIFO - v1): historial para retroceder a la canción previa ("Anterior").
    - ArbolBST (Árbol Binario de Búsqueda - v2): índice jerárquico para ordenamiento alfabético A-Z
      y consultas por rango de títulos.
    - GrafoRecomendaciones (Grafo dirigido - v3): red de recomendaciones y afinidad musical para
      transiciones asistidas entre pares de canciones (BFS), contemplando ciclos y múltiples enlaces.
    """

    def __init__(self):
        self.catalogo = CatalogoCanciones()
        self.cola_reproduccion = Cola()
        self.historial = Pila()
        self.indice_alfabetico = ArbolBST()
        self.grafo_recomendaciones = GrafoRecomendaciones()
        self.cancion_actual: Optional[Cancion] = None

    def registrar_cancion(self, cancion: Cancion) -> None:
        """Registra una nueva canción en el catálogo (hash), en el índice alfabético (BST) y en el grafo."""
        self.catalogo.registrar(cancion)
        self.indice_alfabetico.insertar(cancion)
        self.grafo_recomendaciones.agregar_cancion(cancion)

    def encolar(self, codigo: str) -> Cancion:
        """Busca una canción por su código en el catálogo y la agrega al final de la cola.

        Lanza KeyError si el código no existe en el catálogo (caso límite: no encontrado).
        """
        cancion = self.catalogo.buscar(codigo)
        self.cola_reproduccion.encolar(cancion)
        return cancion

    def reproducir_siguiente(self) -> Cancion:
        """Avanza a la siguiente canción en la cola de reproducción (FIFO).

        Si existía una canción reproduciéndose, la apila en el historial (LIFO).
        Lanza IndexError si la cola de reproducción está vacía (caso límite: vacío).
        """
        if self.cola_reproduccion.esta_vacia():
            raise IndexError("No hay canciones en la cola de reproducción para reproducir.")

        if self.cancion_actual is not None:
            self.historial.apilar(self.cancion_actual)

        self.cancion_actual = self.cola_reproduccion.desencolar()
        return self.cancion_actual

    def reproducir_anterior(self) -> Cancion:
        """Retrocede a la última canción reproducida desapilándola del historial (LIFO).

        Lanza IndexError si el historial está vacío (caso límite: vacío).
        """
        if self.historial.esta_vacia():
            raise IndexError("El historial está vacío, no hay canciones anteriores.")

        cancion_previa = self.historial.desapilar()
        self.cancion_actual = cancion_previa
        return self.cancion_actual

    # --- Flujos v2 (Árbol BST) ---

    def listar_alfabeticamente(self) -> List[Cancion]:
        """Flujo v2: Retorna todas las canciones registradas ordenadas alfabéticamente (A-Z).

        Aprovecha el recorrido in-order del árbol BST.
        """
        return self.indice_alfabetico.recorrido_inorden()

    def buscar_por_rango_titulos(self, inicio: str, fin: str) -> List[Cancion]:
        """Flujo v2: Retorna las canciones cuyos títulos caen en el intervalo alfabético [inicio, fin].

        Consulta acotada que explora únicamente las ramas pertinentes del BST.
        """
        return self.indice_alfabetico.buscar_por_rango(inicio, fin)

    def buscar_por_titulo(self, titulo: str) -> Cancion:
        """Flujo v2: Busca una canción directamente por su título en el BST.

        Lanza KeyError si no existe en el índice (caso límite: no encontrado).
        """
        return self.indice_alfabetico.buscar(titulo)

    # --- Flujos nuevos v3 (Grafo de recomendaciones y transiciones) ---

    def conectar_recomendacion(
        self, codigo_origen: str, codigo_destino: str, bidireccional: bool = False
    ) -> None:
        """Flujo nuevo v3: Conecta dos canciones con un vínculo de recomendación / afinidad.

        Lanza KeyError si alguna de las dos canciones no existe en el catálogo.
        """
        # Validar existencia previa en catálogo
        self.catalogo.buscar(codigo_origen)
        self.catalogo.buscar(codigo_destino)

        self.grafo_recomendaciones.agregar_transicion(
            codigo_origen, codigo_destino, bidireccional=bidireccional
        )

    def obtener_recomendaciones(self, codigo: str) -> List[Cancion]:
        """Flujo nuevo v3: Retorna la lista de canciones directamente recomendadas para una pista dada.

        Lanza KeyError si el código no existe en el catálogo o en el grafo (caso límite: no encontrado).
        """
        self.catalogo.buscar(codigo)
        codigos_vecinos = self.grafo_recomendaciones.recomendaciones_directas(codigo)
        return [self.catalogo.buscar(cod) for cod in codigos_vecinos]

    def generar_playlist_transicion(
        self, codigo_origen: str, codigo_destino: str
    ) -> List[Cancion]:
        """Flujo nuevo v3: Calcula el camino de transición más corto entre dos canciones mediante BFS.

        Permite pasar progresivamente desde una canción inicial hasta un tema de estilo diferente
        siguiendo las recomendaciones intermedias.

        Lanza KeyError si el código de origen o destino no existen en el catálogo.
        Lanza DestinoInalcanzableError si no hay camino en el grafo entre ambas canciones (caso límite: destino inalcanzable).
        """
        self.catalogo.buscar(codigo_origen)
        self.catalogo.buscar(codigo_destino)

        codigos_ruta = self.grafo_recomendaciones.camino_transicion(
            codigo_origen, codigo_destino
        )
        return [self.catalogo.buscar(cod) for cod in codigos_ruta]

    def encolar_camino_transicion(
        self, codigo_origen: str, codigo_destino: str
    ) -> List[Cancion]:
        """Flujo nuevo v3: Calcula la ruta de transición y encola automáticamente los temas en la cola de reproducción."""
        ruta = self.generar_playlist_transicion(codigo_origen, codigo_destino)
        # Encolar a partir del siguiente tema en la ruta (si la lista tiene más de 1 tema)
        for cancion in ruta[1:]:
            self.cola_reproduccion.encolar(cancion)
        return ruta

    def estado(self) -> dict:
        """Retorna un resumen del estado actual del reproductor."""
        return {
            "cancion_actual": str(self.cancion_actual) if self.cancion_actual else None,
            "en_cola": self.cola_reproduccion.tamano(),
            "en_historial": self.historial.tamano(),
            "total_catalogo": self.catalogo.cantidad(),
            "total_arbol_bst": self.indice_alfabetico.cantidad(),
            "total_grafo_vertices": self.grafo_recomendaciones.cantidad_canciones(),
            "total_grafo_aristas": self.grafo_recomendaciones.cantidad_transiciones(),
        }
