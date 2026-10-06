# SIS-211 · Proyecto de curso (2/2026)

Un mismo software que **crece**: v1 (estructuras simples) → v2 (jerárquicas) → v3 (grafos).

**Hoy solo existe la branch `v1`.** No creen `v2` ni `v3`.

| | |
| --- | --- |
| **Estudiante** | Santiago Zamora |
| **Dominio** | Playlist tipo reproductor |
| **Repo** | https://github.com/santiagozb/sis211-proyecto2026.git |

## Mapa v1 (mínimo tres familias distintas)

Familias: arreglo, lista, pila, cola, tabla hash.  
`dict` y `set` son **la misma** familia (hash). Sin árboles ni grafos en v1.

| Flujo del dominio | Qué llega / sale / se busca | Familia | La uso porque… |
| --- | --- | --- | --- |
| **Cola de reproducción ("Siguiente")** | Llegan canciones encoladas para reproducirse; sale la primera canción en turno cuando termina la actual. | Cola | Garantiza el orden FIFO (*First-In, First-Out*), respetando la secuencia en que el usuario agregó los temas a la fila de espera. |
| **Historial de reproducción ("Anterior")** | Cada canción reproducida se apila; al presionar "Anterior", se desapila la última canción escuchada. | Pila | Sigue la disciplina LIFO (*Last-In, First-Out*), permitiendo retroceder de manera inmediata a la última canción reproducida en tiempo $O(1)$. |
| **Catálogo / Biblioteca musical** | Se registran canciones indexadas por código único; se busca una canción por su código para cargarla o encolarla. | Tabla hash | Permite verificar duplicados y consultar canciones por su identificador único en tiempo constante promedio $O(1)$ sin recorrer toda la lista. |

Cómo probar un caso límite (vacío, no encontrado o duplicado):

> Se implementaron pruebas automatizadas en `tests/test_limites.py` para los tres casos límites:
> 1. **Vacío**: Intentar reproducir la siguiente canción cuando la cola de reproducción está vacía (o desapilar con historial vacío). Lanza `IndexError` de forma controlada.
> 2. **No encontrado**: Intentar consultar o encolar una canción mediante un código que no existe en el catálogo. Lanza `KeyError`.
> 3. **Duplicado**: Intentar registrar en el catálogo una canción con un código ya existente. Lanza `ValueError` impidiendo sobrescribir datos.
>
> Para ejecutar las pruebas en terminal:
> ```bash
> python -m unittest tests/test_limites.py
> ```

## Carpetas

- `src/` — clases del dominio (POO). Hoy no codeen.
- `tests/` — un caso límite, cuando implementen.

## Alcance

- v1: clases en `.py` (POO). Entrega Moodle: **2026-10-07 23:59**.
- Este README **no** sustituye la tarea de Moodle.
- v2 y v3: otras branches, más adelante, a partir de `v1`.
