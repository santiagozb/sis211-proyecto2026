"""Estructuras de datos elementales: Pila (LIFO) y Cola (FIFO)."""

from collections import deque
from typing import Any, List


class Pila:
    """Estructura de datos lineal LIFO (Last-In, First-Out).

    Utilizada en el reproductor para gestionar el historial de canciones
    reproducidas y permitir el retorno a la pista anterior.
    """

    def __init__(self):
        self._elementos: List[Any] = []

    def apilar(self, item: Any) -> None:
        """Agrega un elemento en el tope de la pila."""
        self._elementos.append(item)

    def desapilar(self) -> Any:
        """Retira y retorna el elemento en el tope de la pila.

        Lanza IndexError si la pila está vacía (caso límite: vacío).
        """
        if self.esta_vacia():
            raise IndexError("No se puede desapilar de una pila vacía.")
        return self._elementos.pop()

    def tope(self) -> Any:
        """Consulta el elemento en el tope sin retirarlo.

        Lanza IndexError si la pila está vacía.
        """
        if self.esta_vacia():
            raise IndexError("La pila está vacía, no hay elemento en el tope.")
        return self._elementos[-1]

    def esta_vacia(self) -> bool:
        """Indica si la pila no contiene elementos."""
        return len(self._elementos) == 0

    def tamano(self) -> int:
        """Retorna la cantidad de elementos en la pila."""
        return len(self._elementos)

    def vaciar(self) -> None:
        """Elimina todos los elementos de la pila."""
        self._elementos.clear()

    def __len__(self) -> int:
        return len(self._elementos)

    def __repr__(self) -> str:
        return f"Pila({self._elementos!r})"


class Cola:
    """Estructura de datos lineal FIFO (First-In, First-Out).

    Utilizada en el reproductor para gestionar la fila de espera de reproducción
    ("Up Next" / siguiente canción).
    """

    def __init__(self):
        self._elementos = deque()

    def encolar(self, item: Any) -> None:
        """Agrega un elemento al final de la cola."""
        self._elementos.append(item)

    def desencolar(self) -> Any:
        """Retira y retorna el elemento al frente de la cola.

        Lanza IndexError si la cola está vacía (caso límite: vacío).
        """
        if self.esta_vacia():
            raise IndexError("No se puede desencolar de una cola vacía.")
        return self._elementos.popleft()

    def frente(self) -> Any:
        """Consulta el elemento al frente sin retirarlo.

        Lanza IndexError si la cola está vacía.
        """
        if self.esta_vacia():
            raise IndexError("La cola está vacía, no hay elemento al frente.")
        return self._elementos[0]

    def esta_vacia(self) -> bool:
        """Indica si la cola no contiene elementos."""
        return len(self._elementos) == 0

    def tamano(self) -> int:
        """Retorna la cantidad de elementos en la cola."""
        return len(self._elementos)

    def vaciar(self) -> None:
        """Elimina todos los elementos de la cola."""
        self._elementos.clear()

    def __len__(self) -> int:
        return len(self._elementos)

    def __repr__(self) -> str:
        return f"Cola({list(self._elementos)!r})"
