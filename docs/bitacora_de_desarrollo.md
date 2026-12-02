# Bitácora de desarrollo: Juego del Ahorcado

Este documento registra las decisiones tomadas durante el Paso 1, la información en la que se apoyan, las alternativas que se descartaron y la evaluación del resultado. Complementa el diseño funcional y de arquitectura de la Unidad 1 ([diseno_unidad1.pdf](diseno_unidad1.pdf)).

---

## Paso 1. Inicio del desarrollo y configuración del entorno

### 1.1 Entorno elegido

| Elemento | Decisión | Motivo |
|---|---|---|
| Lenguaje | Python 3 (solo biblioteca estándar) | Sintaxis clara para estructuras de control; `random`, `unicodedata`, `pathlib` y `unittest` cubren todo lo necesario sin instalar nada. |
| Editor | Visual Studio Code con la extensión *Python* | Ejecuta, depura y muestra los cambios de Git en la misma ventana. |
| Control de versiones | Git + repositorio en GitHub, rama `main`, etiquetas `paso-1` y `paso-2` | Cada entrega queda marcada y se puede comparar con la anterior. |
| Diagramas de flujo | RAPTOR, modo *Novice* | Los diagramas se pueden **ejecutar**, así se comprueba la lógica antes de programarla. |
| Pruebas | `unittest` | Viene con Python y permite probar el Modelo y el Validador sin interfaz. |

### 1.2 Información consultada y cómo se usó

1. **RAPTOR como herramienta de diseño** (Carlisle et al., 2005). Los autores sostienen que un entorno de diagramas de flujo ejecutables reduce la carga de sintaxis y que sus estudiantes resolvieron mejor los algoritmos con RAPTOR que con un lenguaje tradicional o con diagramas en papel. *Cómo se usó:* cada funcionalidad se convirtió en un subdiagrama que se puede ejecutar paso a paso. *Evaluación crítica:* el estudio lo hicieron los propios creadores de la herramienta y en un solo contexto (la Academia de la Fuerza Aérea de EE. UU.), así que su conclusión no se toma como regla general. Además, el modo *Novice* obliga a que todos los subdiagramas compartan variables globales, lo que contradice el encapsulamiento que pide la arquitectura MVC. Por eso RAPTOR se usó para validar la **lógica**, y la **arquitectura** se aplicó en Python.

2. **Guía de estilo PEP 8** (van Rossum et al., 2001). Recomienda nombres `snake_case` para funciones y módulos y `CapWords` para clases. *Cómo se usó:* `ControladorJuego`, `ValidadorEntrada`, `adivinar_letra()`, etc. *Evaluación crítica:* los ejemplos de PEP 8 están en inglés, pero la misma guía pide priorizar la coherencia dentro del proyecto; por eso se mantuvieron en español los nombres que ya definía el diseño (Tabla 10).

3. **Buenas prácticas de Git** (Chacon y Straub, 2014). Se recomienda guardar cambios pequeños con mensajes que expliquen qué se hizo y marcar las versiones con etiquetas. *Cómo se usó:* un commit por avance (estructura, diagramas, Modelo y Validador, demo) y la etiqueta `paso-1`. *Evaluación crítica:* el libro también describe flujos con varias ramas; en un proyecto de una sola persona eso agrega trabajo sin beneficio claro, así que se trabajó en `main`.

4. **Documentación de Python: `unicodedata` y `unittest`** (Python Software Foundation, s. f.-a, s. f.-b). La forma de normalización NFD separa una letra de su tilde (`Á` → `A` + `´`), lo que permite quitar tildes descartando las marcas diacríticas. *Evaluación crítica:* aplicada sin más, NFD también separa la `Ñ` en `N` + `~` y convertiría `AÑO` en `ANO`, lo que rompe la regla 4 del juego (la Ñ es una letra). Por eso `normalizar()` trata la Ñ como excepción, y hay una prueba que lo verifica.

5. **Pruebas y arquitectura** (Sommerville, 2016; Buschmann et al., 1996). Sommerville distingue las pruebas de unidad, de componentes y de sistema durante el desarrollo; Buschmann et al. describen MVC como una forma de separar los datos, la presentación y el control. *Cómo se usó:* se siguió el orden que proponía la conclusión del diseño: primero el Modelo y el Validador con pruebas de unidad. *Evaluación crítica:* para un juego de consola pequeño, MVC agrega clases e intermediarios; se aceptó ese costo porque RNF-04 lo exige y porque permite probar las reglas sin teclado.

### 1.3 Posición adoptada

La lógica del juego debe construirse y probarse **antes** que la interfaz, y el diagrama de flujo debe ser **ejecutable** para comprobar esa lógica antes de escribir el código.

Esta posición tiene límites: exige más estructura al inicio que un programa de un solo archivo, y RAPTOR impone variables globales y textos sin tildes. La alternativa de escribir primero un script rápido tiene la ventaja de mostrar resultados antes; esa idea se integró con una **demo de consola** en el Paso 1, que usa el Modelo y el Validador ya probados.

### 1.4 Avance entregado en el Paso 1

- Repositorio en GitHub con README, `.gitignore` y la estructura de carpetas de la arquitectura.
- `diagramas/Ahorcado.rap`: 20 subdiagramas ejecutables, uno por funcionalidad, con comentarios que indican su caso de uso.
- `ahorcado/partida.py` (Modelo) y `ahorcado/validador.py` (Validador) completos, con 23 pruebas de unidad.
- Esqueleto documentado de la Vista, el Controlador, el Gestor y el Repositorio (pendientes para el Paso 2).
- `main.py`: demo que recorre el ciclo de juego de la Figura 2 con una lista corta de palabras.

### 1.5 Conclusiones del Paso 1 e implicaciones

- Para que los diagramas se pudieran ejecutar hubo que precisar casos que el diseño dejaba abiertos: qué pasa si se arriesga dos veces la misma palabra, cómo distinguir un comando de una palabra o qué hacer con una entrada vacía. *Implicación:* el código del Paso 2 hereda esas decisiones en lugar de improvisarlas.
- El Modelo y el Validador no dependen de la consola. *Implicación:* la Vista y el Controlador se pueden agregar sin reescribirlos.
- Riesgo detectado: si el banco no tiene palabras para una categoría y dificultad, el juego no puede empezar. *Consecuencia:* en el Paso 2 hay que definir qué hacer en ese caso.

---

## Referencias

Buschmann, F., Meunier, R., Rohnert, H., Sommerlad, P., & Stal, M. (1996). *Pattern-oriented software architecture: A system of patterns* (Vol. 1). Wiley.

Carlisle, M. C., Wilson, T. A., Humphries, J. W., & Hadfield, S. M. (2005). RAPTOR: A visual programming environment for teaching algorithmic problem solving. *ACM SIGCSE Bulletin, 37*(1), 176–180. https://doi.org/10.1145/1047124.1047411

Chacon, S., & Straub, B. (2014). *Pro Git* (2.ª ed.). Apress. https://git-scm.com/book/es/v2

Python Software Foundation. (s. f.-a). *unicodedata: Unicode Database*. https://docs.python.org/3/library/unicodedata.html

Python Software Foundation. (s. f.-b). *unittest: Unit testing framework*. https://docs.python.org/3/library/unittest.html

Sommerville, I. (2016). *Software engineering* (10.ª ed.). Pearson.

van Rossum, G., Warsaw, B., & Coghlan, N. (2001). *PEP 8: Style guide for Python code*. https://peps.python.org/pep-0008/
