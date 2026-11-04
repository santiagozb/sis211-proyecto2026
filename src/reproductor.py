"""Reproductor de música que coordina Catálogo (Hash), Cola (FIFO), Historial (LIFO) y BST (Jerárquica)."""

from typing import List, Optional
from .dominio import Cancion
from .estructuras import Pila, Cola
from .catalogo import CatalogoCanciones
from .arbol_bst import ArbolBST


class Reproductor:
    """Controlador central del reproductor musical.

    Integra:
    - CatalogoCanciones (Tabla Hash - v1): acceso rápido O(1) al repertorio y control de duplicados.
    - Cola (FIFO - v1): canciones pendientes por reproducir ("Siguiente / Up Next").
    - Pila (LIFO - v1): historial para retroceder a la canción previa ("Anterior").
    - ArbolBST (Árbol Binario de Búsqueda - v2): índice jerárquico para ordenamiento alfabético A-Z
      y consultas por rango de títulos.
    """

    def __init__(self):
        self.catalogo = CatalogoCanciones()
        self.cola_reproduccion = Cola()
        self.historial = Pila()
        self.indice_alfabetico = ArbolBST()
        self.cancion_actual: Optional[Cancion] = None

    def registrar_cancion(self, cancion: Cancion) -> None:
        """Registra una nueva canción en el catálogo (hash) y en el índice alfabético (BST)."""
        self.catalogo.registrar(cancion)
        self.indice_alfabetico.insertar(cancion)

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

    # --- Flujos nuevos v2 (Árbol BST) ---

    def listar_alfabeticamente(self) -> List[Cancion]:
        """Flujo nuevo v2: Retorna todas las canciones registradas ordenadas alfabéticamente (A-Z).

        Aprovecha el recorrido in-order del árbol BST.
        """
        return self.indice_alfabetico.recorrido_inorden()

    def buscar_por_rango_titulos(self, inicio: str, fin: str) -> List[Cancion]:
        """Flujo nuevo v2: Retorna las canciones cuyos títulos caen en el intervalo alfabético [inicio, fin].

        Consulta acotada que explora únicamente las ramas pertinentes del BST.
        """
        return self.indice_alfabetico.buscar_por_rango(inicio, fin)

    def buscar_por_titulo(self, titulo: str) -> Cancion:
        """Flujo nuevo v2: Busca una canción directamente por su título en el BST.

        Lanza KeyError si no existe en el índice (caso límite: no encontrado).
        """
        return self.indice_alfabetico.buscar(titulo)

    def estado(self) -> dict:
        """Retorna un resumen del estado actual del reproductor."""
        return {
            "cancion_actual": str(self.cancion_actual) if self.cancion_actual else None,
            "en_cola": self.cola_reproduccion.tamano(),
            "en_historial": self.historial.tamano(),
            "total_catalogo": self.catalogo.cantidad(),
            "total_arbol_bst": self.indice_alfabetico.cantidad(),
        }
