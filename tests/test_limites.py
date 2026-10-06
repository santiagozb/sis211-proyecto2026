"""Pruebas de casos límite para el proyecto v1 (Playlist tipo reproductor).

Evalúa los tres casos límites fundamentales:
1. Vacío: operaciones sobre cola o pila sin elementos.
2. No encontrado: búsqueda de canción con código inexistente en catálogo.
3. Duplicado: intento de registro de canción con código ya existente.
"""

import unittest
from src.dominio import Cancion
from src.estructuras import Pila, Cola
from src.catalogo import CatalogoCanciones
from src.reproductor import Reproductor


def test_caso_limite():
    """Función de prueba requerida por la plantilla para verificar casos límite."""
    # 1. Caso límite: Vacío (cola y pila vacías)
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

    # 2. Caso límite: No encontrado (código inexistente en catálogo)
    catalogo = CatalogoCanciones()
    try:
        catalogo.buscar("COD_INEXISTENTE")
        assert False, "Debería haber lanzado KeyError por código no encontrado"
    except KeyError:
        pass

    # 3. Caso límite: Duplicado (mismo código en catálogo)
    c1 = Cancion("C01", "Cancion A", "Artista 1", 180)
    c2 = Cancion("C01", "Cancion B", "Artista 2", 200)
    catalogo.registrar(c1)
    try:
        catalogo.registrar(c2)
        assert False, "Debería haber lanzado ValueError por código duplicado"
    except ValueError:
        pass


class TestCasosLimite(unittest.TestCase):
    """Conjunto de pruebas con unittest para validación formal y automatizada."""

    def setUp(self):
        self.reproductor = Reproductor()
        self.c1 = Cancion("C01", "Bohemian Rhapsody", "Queen", 354)
        self.c2 = Cancion("C02", "Hotel California", "Eagles", 391)

    def test_caso_vacio_cola_desencolar(self):
        """Caso límite vacío: desencolar de una cola vacía debe lanzar IndexError."""
        cola = Cola()
        self.assertTrue(cola.esta_vacia())
        with self.assertRaises(IndexError) as ctx:
            cola.desencolar()
        self.assertIn("vacía", str(ctx.exception).lower())

    def test_caso_vacio_pila_desapilar(self):
        """Caso límite vacío: desapilar de una pila vacía debe lanzar IndexError."""
        pila = Pila()
        self.assertTrue(pila.esta_vacia())
        with self.assertRaises(IndexError) as ctx:
            pila.desapilar()
        self.assertIn("vacía", str(ctx.exception).lower())

    def test_caso_vacio_reproductor_sin_cola(self):
        """Caso límite vacío: reproducir siguiente sin cola debe lanzar IndexError."""
        with self.assertRaises(IndexError):
            self.reproductor.reproducir_siguiente()

    def test_caso_vacio_reproductor_sin_historial(self):
        """Caso límite vacío: reproducir anterior sin historial previo debe lanzar IndexError."""
        with self.assertRaises(IndexError):
            self.reproductor.reproducir_anterior()

    def test_caso_no_encontrado_en_catalogo(self):
        """Caso límite no encontrado: buscar código inexistente debe lanzar KeyError."""
        self.reproductor.registrar_cancion(self.c1)
        with self.assertRaises(KeyError):
            self.reproductor.catalogo.buscar("CODIGO_QUE_NO_EXISTE")

    def test_caso_no_encontrado_al_encolar(self):
        """Caso límite no encontrado: encolar código que no existe debe lanzar KeyError."""
        with self.assertRaises(KeyError):
            self.reproductor.encolar("NO_EXISTE")

    def test_caso_duplicado_en_catalogo(self):
        """Caso límite duplicado: registrar dos canciones con el mismo código debe lanzar ValueError."""
        self.reproductor.registrar_cancion(self.c1)
        otra_con_mismo_codigo = Cancion("C01", "Otra cancion", "Otro artista", 120)
        with self.assertRaises(ValueError) as ctx:
            self.reproductor.registrar_cancion(otra_con_mismo_codigo)
        self.assertIn("duplicada", str(ctx.exception).lower())


if __name__ == "__main__":
    unittest.main()
