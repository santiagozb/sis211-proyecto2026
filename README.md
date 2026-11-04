# SIS-211 · Proyecto de curso (2/2026)

Un mismo software que **crece**: v1 (estructuras simples) → v2 (jerárquicas) → v3 (grafos).

**Rama actual: `v2` (estructuras jerárquicas).** Creada a partir de `v1`.

| | |
| --- | --- |
| **Estudiante** | Santiago Zamora |
| **Dominio** | Playlist tipo reproductor |
| **Repo** | https://github.com/santiagozb/sis211-proyecto2026.git |

---

## Ampliación v2 (Estructura Jerárquica)

En **v2** se incorpora una estructura de datos jerárquica no lineal (**BST**) para extender las capacidades del reproductor sin alterar el código base de v1.

### Protocolo de análisis v2

| Flujo nuevo | ¿Qué se ordena, se busca en rango o se anida? | Familia | “La uso porque…” | Caso límite |
| --- | --- | --- | --- | --- |
| **Listado alfabético y búsqueda por rango de títulos** | Los títulos de las canciones se ordenan alfabéticamente para permitir el listado en orden estricto (A-Z) y la consulta acotada de temas en un intervalo [inicio, fin]. | BST (*Árbol Binario de Búsqueda*) | La tabla hash de v1 encuentra canciones por código en $O(1)$, pero no mantiene orden alfabético ni permite listar o consultar por rangos de títulos sin procesar y ordenar todo el catálogo en memoria. El BST mantiene los títulos ordenados naturalmente, permitiendo recorridos in-order en $O(n)$ y búsquedas acotadas por rango en $O(\log n)$. | **No encontrado / Vacío**: Buscar un título inexistente en el árbol lanza `KeyError`; consultar un rango en un árbol vacío o sin coincidencias retorna una lista vacía `[]`. |

### Casos límite implementados y probados en v2

Se añadieron pruebas automatizadas en `tests/test_limites.py` para verificar:
1. **Vacío**: Búsqueda en un BST vacío (lanza `KeyError`); recorrido in-order y consulta por rango en un árbol vacío retornan listas vacías `[]`.
2. **No encontrado**: Búsqueda por título inexistente en un BST con canciones (lanza `KeyError`).
3. **Rango sin coincidencias**: Búsqueda por rango donde ningún título califica (retorna `[]`).
4. **Orden alfabético**: Verificación de que el recorrido in-order retorne las canciones en orden lexicográfico ascendente sin importar el orden de inserción.

Para ejecutar todas las pruebas (v1 + v2) en terminal:
```bash
python -m unittest tests/test_limites.py
```

---

## Mapa v1 (Estructuras Simples - Historial)

Familias: arreglo, lista, pila, cola, tabla hash.  
`dict` y `set` son **la misma** familia (hash). Sin árboles ni grafos en v1.

| Flujo del dominio | Qué llega / sale / se busca | Familia | La uso porque… |
| --- | --- | --- | --- |
| **Cola de reproducción ("Siguiente")** | Llegan canciones encoladas para reproducirse; sale la primera canción en turno cuando termina la actual. | Cola | Garantiza el orden FIFO (*First-In, First-Out*), respetando la secuencia en que el usuario agregó los temas a la fila de espera. |
| **Historial de reproducción ("Anterior")** | Cada canción reproducida se apila; al presionar "Anterior", se desapila la última canción escuchada. | Pila | Sigue la disciplina LIFO (*Last-In, First-Out*), permitiendo retroceder de manera inmediata a la última canción reproducida en tiempo $O(1)$. |
| **Catálogo / Biblioteca musical** | Se registran canciones indexadas por código único; se busca una canción por su código para cargarla o encolarla. | Tabla hash | Permite verificar duplicados y consultar canciones por su identificador único en tiempo constante promedio $O(1)$ sin recorrer toda la lista. |

Casos límite de v1 (`tests/test_limites.py`):
1. **Vacío**: Desencolar de cola vacía o desapilar de historial vacío lanza `IndexError`.
2. **No encontrado**: Consultar o encolar un código inexistente en el catálogo lanza `KeyError`.
3. **Duplicado**: Registrar en el catálogo una canción con código repetido lanza `ValueError`.

---

## Estructura del proyecto

- `src/`
  - `dominio.py` — Entidad `Cancion` (código, título, artista, duración).
  - `estructuras.py` — Estructuras lineales: `Pila` (LIFO) y `Cola` (FIFO).
  - `catalogo.py` — Estructura asociativa: `CatalogoCanciones` (Tabla Hash).
  - `arbol_bst.py` — Estructura jerárquica: `ArbolBST` y `NodoBST` (**nuevo en v2**).
  - `reproductor.py` — Controlador central `Reproductor` integrando catálogo, cola, historial y BST.
  - `__init__.py` — Exportación limpia del paquete `src`.
- `tests/`
  - `test_limites.py` — Casos límites y validación formal de flujos para v1 y v2.

---

## Alcance

- **v1**: Estructuras simples (POO). Entrega Moodle: **2026-10-07 23:59**. *(Completado)*
- **v2**: Jerarquías (BST) en branch `v2`. Entrega: **2026-11-04 23:59** (10 %).
- **v3**: Grafos, próxima entrega a partir de `v2`.
