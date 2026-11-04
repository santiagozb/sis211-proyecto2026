"""Pruebas de casos límite para el proyecto SIS-211 (Playlist tipo reproductor).

Evalúa los casos límites de v1 y v2:
v1 (estructuras simples):
  1. Vacío: operaciones sobre cola o pila sin elementos.
  2. No encontrado: búsqueda de canción con código inexistente en catálogo hash.
  3. Duplicado: intento de registro de canción con código ya existente en catálogo.

v2 (estructura jerárquica - BST):
  4. Vacío: búsqueda en BST vacío o recorrido sobre árbol sin nodos.
  5. No encontrado: búsqueda de título inexistente en el BST (KeyError).
  6. Rango sin coincidencias: búsqueda por rango donde ningún título califica (lista vacía).
"""

import unittest
from src.dominio import Cancion
from src.estructuras import Pila, Cola
from src.catalogo import CatalogoCanciones
from src.arbol_bst import ArbolBST
from src.reproductor import Reproductor


def test_caso_limite():
    """Función de prueba requerida por la plantilla para verificar casos límite."""
    # --- Casos límite v1 ---
    # 1. Vacío: cola y pila
    cola = Cola()
    try:
        cola.desencolar()
        assert False, "Debería haber lanzado IndexError por cola vacía"
    except IndexError:
        pass

    pila = Pila()
    try:
        pila.desapilar()
        assert False, "Debería haber lanzado IndexError por pila vacía"
    except IndexError:
        pass

    # 2. No encontrado: código inexistente en catálogo hash
    catalogo = CatalogoCanciones()
    try:
        catalogo.buscar("COD_INEXISTENTE")
        assert False, "Debería haber lanzado KeyError por código no encontrado"
    except KeyError:
        pass

    # 3. Duplicado: mismo código en catálogo hash
    c1 = Cancion("C01", "Bohemian Rhapsody", "Queen", 354)
    c2 = Cancion("C01", "Hotel California", "Eagles", 391)
    catalogo.registrar(c1)
    try:
        catalogo.registrar(c2)
        assert False, "Debería haber lanzado ValueError por código duplicado"
    except ValueError:
        pass

    # --- Casos límite v2 (Árbol BST) ---
    # 4. Vacío en BST
    arbol = ArbolBST()
    assert arbol.esta_vacio() is True
    assert arbol.recorrido_inorden() == []
    assert arbol.buscar_por_rango("A", "Z") == []
    try:
        arbol.buscar("Cualquier Titulo")
        assert False, "Debería haber lanzado KeyError por búsqueda en árbol vacío"
    except KeyError:
        pass

    # 5. No encontrado en BST con elementos
    arbol.insertar(c1)
    try:
        arbol.buscar("Título Inexistente")
        assert False, "Debería haber lanzado KeyError por título no encontrado"
    except KeyError:
        pass

    # 6. Rango sin coincidencias
    coincidencias = arbol.buscar_por_rango("X", "Z")
    assert coincidencias == [], "Debería retornar lista vacía si ninguna canción cae en el rango"


class TestCasosLimite(unittest.TestCase):
    """Conjunto de pruebas con unittest para validación formal y automatizada."""

    def setUp(self):
        self.reproductor = Reproductor()
        self.c1 = Cancion("C01", "Bohemian Rhapsody", "Queen", 354)
        self.c2 = Cancion("C02", "Hotel California", "Eagles", 391)
        self.c3 = Cancion("C03", "Imagine", "John Lennon", 183)
        self.c4 = Cancion("C04", "Yesterday", "The Beatles", 125)
        self.c5 = Cancion("C05", "Billie Jean", "Michael Jackson", 294)

    # === Tests v1 ===

    def test_caso_vacio_cola_desencolar(self):
        """Caso límite v1 vacío: desencolar de una cola vacía debe lanzar IndexError."""
        cola = Cola()
        self.assertTrue(cola.esta_vacia())
        with self.assertRaises(IndexError) as ctx:
            cola.desencolar()
        self.assertIn("vacía", str(ctx.exception).lower())

    def test_caso_vacio_pila_desapilar(self):
        """Caso límite v1 vacío: desapilar de una pila vacía debe lanzar IndexError."""
        pila = Pila()
        self.assertTrue(pila.esta_vacia())
        with self.assertRaises(IndexError) as ctx:
            pila.desapilar()
        self.assertIn("vacía", str(ctx.exception).lower())

    def test_caso_vacio_reproductor_sin_cola(self):
        """Caso límite v1 vacío: reproducir siguiente sin cola debe lanzar IndexError."""
        with self.assertRaises(IndexError):
            self.reproductor.reproducir_siguiente()

    def test_caso_vacio_reproductor_sin_historial(self):
        """Caso límite v1 vacío: reproducir anterior sin historial previo debe lanzar IndexError."""
        with self.assertRaises(IndexError):
            self.reproductor.reproducir_anterior()

    def test_caso_no_encontrado_en_catalogo(self):
        """Caso límite v1 no encontrado: buscar código inexistente debe lanzar KeyError."""
        self.reproductor.registrar_cancion(self.c1)
        with self.assertRaises(KeyError):
            self.reproductor.catalogo.buscar("CODIGO_QUE_NO_EXISTE")

    def test_caso_no_encontrado_al_encolar(self):
        """Caso límite v1 no encontrado: encolar código que no existe debe lanzar KeyError."""
        with self.assertRaises(KeyError):
            self.reproductor.encolar("NO_EXISTE")

    def test_caso_duplicado_en_catalogo(self):
        """Caso límite v1 duplicado: registrar dos canciones con el mismo código debe lanzar ValueError."""
        self.reproductor.registrar_cancion(self.c1)
        otra_con_mismo_codigo = Cancion("C01", "Otra cancion", "Otro artista", 120)
        with self.assertRaises(ValueError) as ctx:
            self.reproductor.registrar_cancion(otra_con_mismo_codigo)
        self.assertIn("duplicada", str(ctx.exception).lower())

    # === Tests v2 (Árbol BST) ===

    def test_caso_vacio_bst_buscar(self):
        """Caso límite v2 vacío: buscar en árbol BST vacío debe lanzar KeyError."""
        arbol = ArbolBST()
        self.assertTrue(arbol.esta_vacio())
        with self.assertRaises(KeyError) as ctx:
            arbol.buscar("Imagine")
        self.assertIn("no encontrada", str(ctx.exception).lower())

    def test_caso_vacio_bst_recorrido_y_rango(self):
        """Caso límite v2 vacío: recorrido in-order y rango en árbol vacío retornan lista vacía."""
        arbol = ArbolBST()
        self.assertEqual(arbol.recorrido_inorden(), [])
        self.assertEqual(arbol.buscar_por_rango("A", "Z"), [])

    def test_caso_no_encontrado_bst(self):
        """Caso límite v2 no encontrado: buscar título inexistente en árbol poblado debe lanzar KeyError."""
        self.reproductor.registrar_cancion(self.c1)
        self.reproductor.registrar_cancion(self.c2)
        with self.assertRaises(KeyError):
            self.reproductor.buscar_por_titulo("Stairway to Heaven")

    def test_flujo_orden_alfabetico_bst(self):
        """Flujo v2: el recorrido in-order del BST debe listar las canciones estrictamente ordenadas A-Z."""
        # Se registran en orden desordenado
        self.reproductor.registrar_cancion(self.c1)  # Bohemian Rhapsody
        self.reproductor.registrar_cancion(self.c2)  # Hotel California
        self.reproductor.registrar_cancion(self.c3)  # Imagine
        self.reproductor.registrar_cancion(self.c4)  # Yesterday
        self.reproductor.registrar_cancion(self.c5)  # Billie Jean

        canciones_ordenadas = self.reproductor.listar_alfabeticamente()
        titulos = [c.titulo for c in canciones_ordenadas]
        titulos_esperados = [
            "Billie Jean",
            "Bohemian Rhapsody",
            "Hotel California",
            "Imagine",
            "Yesterday",
        ]
        self.assertEqual(titulos, titulos_esperados)

    def test_flujo_busqueda_por_rango_bst(self):
        """Flujo v2: búsqueda acotada por rango de títulos [inicio, fin]."""
        self.reproductor.registrar_cancion(self.c1)  # Bohemian Rhapsody
        self.reproductor.registrar_cancion(self.c2)  # Hotel California
        self.reproductor.registrar_cancion(self.c3)  # Imagine
        self.reproductor.registrar_cancion(self.c4)  # Yesterday
        self.reproductor.registrar_cancion(self.c5)  # Billie Jean

        # Rango entre "B" y "I" (debe incluir Billie Jean, Bohemian Rhapsody, Hotel California, Imagine)
        rango = self.reproductor.buscar_por_rango_titulos("B", "I")
        titulos_rango = [c.titulo for c in rango]
        self.assertEqual(
            titulos_rango,
            ["Billie Jean", "Bohemian Rhapsody", "Hotel California", "Imagine"],
        )

    def test_caso_rango_sin_coincidencias_bst(self):
        """Caso límite v2 rango: rango donde ningún título coincide debe retornar lista vacía."""
        self.reproductor.registrar_cancion(self.c1)  # Bohemian Rhapsody
        self.reproductor.registrar_cancion(self.c2)  # Hotel California

        # Ninguna canción comienza entre K y Z
        rango = self.reproductor.buscar_por_rango_titulos("K", "Z")
        self.assertEqual(rango, [])


if __name__ == "__main__":
    unittest.main()
