# SIS-211 · Proyecto de curso (2/2026)

Un mismo software que **crece**: v1 (estructuras simples) → v2 (jerárquicas) → v3 (grafos).

**Rama actual: `v3` (grafos).** Creada a partir de `v2`.

| | |
| --- | --- |
| **Estudiante** | Santiago Zamora |
| **Dominio** | Playlist tipo reproductor |
| **Repo** | https://github.com/santiagozb/sis211-proyecto2026.git |

---

## Ampliación v3 (Grafo de Recomendaciones y Transiciones)

En **v3** se incorpora una estructura de datos no lineal (**Grafo dirigido**) para modelar redes de afinidad y recomendaciones musicales entre canciones, permitiendo encontrar rutas de transición asistidas entre cualquier par de pistas sin alterar el código de v1 ni de v2.

### ¿Por qué el vínculo NO es un árbol?
1. **Ciclos:** En un sistema de recomendación musical, la canción A puede recomendar la B, la B recomendar la C, y la C sugerir nuevamente la canción A ($A \to B \to C \to A$), formando ciclos de continuidad musical. Los árboles prohíben estrictamente los ciclos.
2. **Más de un padre (convergencia):** Dos o más canciones de distinto estilo o autor pueden recomendar ambas la misma canción puente ($A \to C$ y $B \to C$). En un árbol cada nodo posee exclusivamente un único padre.
3. **Caminos entre pares arbitrarios:** Permite encontrar la ruta más corta de transición musical entre cualquier par de canciones del catálogo mediante búsqueda en anchura (**BFS**), conectando pistas distantes a través de afinidades intermedias.

### Protocolo de análisis v3

| Flujo nuevo | ¿Qué relación o camino se modela? | Familia | “Lo uso porque…” | Caso límite |
| --- | --- | --- | --- | --- |
| **Generación de playlist de transición y recomendaciones entre pares** | Transiciones dirigidas entre canciones recomendadas para crear rutas de continuidad musical entre dos pistas arbitrarias. | Grafo (*Lista de Adyacencia*) | La tabla hash de v1 busca por código en $O(1)$ y el árbol BST de v2 ordena títulos alfabéticamente en $O(\log n)$, pero ninguna de esas estructuras permite modelar relaciones muchos a muchos (M:N), caminos de transición entre pares de canciones ni ciclos de afinidad musical. El grafo modela con exactitud redes de continuidad donde varias canciones convergen en una misma recomendación y forman ciclos, permitiendo calcular la ruta de transición más corta entre dos temas distantes mediante BFS. | **Destino inalcanzable / Vacío**: Intentar generar una ruta entre canciones no conectadas lanza `DestinoInalcanzableError`; buscar recomendaciones en un grafo vacío o para un código inexistente lanza `KeyError`. |

### Casos límite implementados y probados en v3

Se añadieron pruebas automatizadas en `tests/test_limites.py` para verificar:
1. **Destino inalcanzable:** Intentar calcular una ruta de transición entre dos canciones que pertenecen a componentes desconectadas (sin aristas intermedias) lanza `DestinoInalcanzableError`.
2. **Vacío:** Grafo sin vértices ni aristas (`esta_vacio() == True`, longitud 0).
3. **No encontrado:** Intentar buscar recomendaciones o caminos hacia canciones con identificadores no registrados lanza `KeyError`.
4. **Demostración formal de No-Árbol:** Verificación de ciclos ($A \to B \to A$) con `tiene_ciclo()` y convergencia de múltiples nodos padre hacia un mismo destino.
5. **Ruta mínima BFS:** Verificación de que la playlist de transición generada elija la ruta con menor número de saltos entre dos canciones.

Para ejecutar todas las pruebas (v1 + v2 + v3) en terminal:
```bash
python -m unittest tests/test_limites.py
```

---

## Ampliación v2 (Estructura Jerárquica - BST)

En **v2** se incorporó un **BST** para extender las capacidades del reproductor mediante un índice ordenado alfabéticamente.

| Flujo | ¿Qué se ordena o busca en rango? | Familia | “La uso porque…” | Caso límite |
| --- | --- | --- | --- | --- |
| **Listado alfabético y búsqueda por rango de títulos** | Los títulos de las canciones se ordenan alfabéticamente para permitir el listado en orden estricto (A-Z) y la consulta acotada de temas en un intervalo [inicio, fin]. | BST (*Árbol Binario de Búsqueda*) | La tabla hash de v1 encuentra canciones por código en $O(1)$, pero no mantiene orden alfabético ni permite listar o consultar por rangos de títulos sin procesar y ordenar todo el catálogo en memoria. El BST mantiene los títulos ordenados naturalmente, permitiendo recorridos in-order en $O(n)$ y búsquedas acotadas por rango en $O(\log n)$. | **No encontrado / Vacío**: Buscar un título inexistente en el árbol lanza `KeyError`; consultar un rango en un árbol vacío o sin coincidencias retorna una lista vacía `[]`. |

---

## Mapa v1 (Estructuras Simples - Historial)

Familias: arreglo, lista, pila, cola, tabla hash.

| Flujo del dominio | Qué llega / sale / se busca | Familia | La uso porque… |
| --- | --- | --- | --- |
| **Cola de reproducción ("Siguiente")** | Llegan canciones encoladas para reproducirse; sale la primera canción en turno cuando termina la actual. | Cola | Garantiza el orden FIFO (*First-In, First-Out*), respetando la secuencia en que el usuario agregó los temas a la fila de espera. |
| **Historial de reproducción ("Anterior")** | Cada canción reproducida se apila; al presionar "Anterior", se desapila la última canción escuchada. | Pila | Sigue la disciplina LIFO (*Last-In, First-Out*), permitiendo retroceder de manera inmediata a la última canción reproducida en tiempo $O(1)$. |
| **Catálogo / Biblioteca musical** | Se registran canciones indexadas por código único; se busca una canción por su código para cargarla o encolarla. | Tabla hash | Permite verificar duplicados y consultar canciones por su identificador único en tiempo constante promedio $O(1)$ sin recorrer toda la lista. |

---

## Estructura del proyecto

- `src/`
  - `dominio.py` — Entidad `Cancion` (código, título, artista, duración).
  - `estructuras.py` — Estructuras lineales: `Pila` (LIFO) y `Cola` (FIFO) (v1).
  - `catalogo.py` — Estructura asociativa: `CatalogoCanciones` (Tabla Hash) (v1).
  - `arbol_bst.py` — Estructura jerárquica: `ArbolBST` y `NodoBST` (v2).
  - `grafo.py` — Estructura no lineal: `GrafoRecomendaciones` y `DestinoInalcanzableError` (**nuevo en v3**).
  - `reproductor.py` — Controlador central `Reproductor` integrando catálogo, cola, historial, BST y grafo.
  - `__init__.py` — Exportación del paquete `src`.
- `tests/`
  - `test_limites.py` — Casos límites y validación formal de flujos para v1, v2 y v3.

---

## Alcance

- **v1**: Estructuras simples (POO). Entrega Moodle: **2026-10-07 23:59**. *(Completado)*
- **v2**: Jerarquías (BST) en branch `v2`. Entrega: **2026-11-04 23:59**. *(Completado)*
- **v3**: Grafos en branch `v3`. Entrega: **2026-11-27**. *(Completado)*
