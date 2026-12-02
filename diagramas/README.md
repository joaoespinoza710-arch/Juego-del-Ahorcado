# Diagramas de flujo en RAPTOR

`Ahorcado.rap` contiene el Juego del Ahorcado completo como diagrama de flujo **ejecutable** en RAPTOR. Está dividido en 20 subdiagramas (pestañas): el principal (`main`) sigue la Figura 2 del diseño y cada uno de los demás corresponde a una funcionalidad o caso de uso.

## Cómo abrirlo y ejecutarlo

1. Instala RAPTOR para Windows desde <https://raptor.martincarlisle.com>.
2. Abre RAPTOR y elige **File > Open** > `Ahorcado.rap`.
3. Mueve la barra de velocidad de la barra de herramientas hacia la derecha y ejecuta con **Run > Execute to Completion** (o el botón de reproducir). RAPTOR pedirá cada dato en una ventana y mostrará el juego en la ventana *MasterConsole*.
4. Para ver el dibujo del ahorcado alineado, en la *MasterConsole* elige **Font > Courier**.

Si usas la edición multiplataforma (*RAPTOR Avalonia*), primero cambia el nombre de una copia a `Ahorcado.oldrap`, ábrela y guárdala otra vez como `.rap` (Avalonia usa un formato nuevo).

## Subdiagramas

| # | Subdiagrama | Caso de uso | Imagen |
|---|---|---|---|
| 0 | `main` | Flujo general (Figura 2) | [ver](img/00_main.png) |
| 1 | `Mostrar_Instrucciones` | CU-09 | [ver](img/01_Mostrar_Instrucciones.png) |
| 2 | `Elegir_Categoria` | CU-03 | [ver](img/02_Elegir_Categoria.png) |
| 3 | `Elegir_Dificultad` | CU-03 | [ver](img/03_Elegir_Dificultad.png) |
| 4 | `Seleccionar_Palabra` | CU-02 | [ver](img/04_Seleccionar_Palabra.png) |
| 5 | `Extraer_Palabra` | CU-02 (apoyo) | [ver](img/05_Extraer_Palabra.png) |
| 6 | `Iniciar_Partida` | CU-01 | [ver](img/06_Iniciar_Partida.png) |
| 7 | `Mostrar_Estado` | CU-08 | [ver](img/07_Mostrar_Estado.png) |
| 8 | `Dibujar_Ahorcado` | CU-08 (apoyo) | [ver](img/08_Dibujar_Ahorcado.png) |
| 9 | `Leer_Jugada` | CU-04 / CU-05 | [ver](img/09_Leer_Jugada.png) |
| 10 | `Normalizar_Jugada` | CU-06 (apoyo) | [ver](img/10_Normalizar_Jugada.png) |
| 11 | `Quitar_Tildes` | CU-06 (apoyo) | [ver](img/11_Quitar_Tildes.png) |
| 12 | `Procesar_Turno` | Coordina CU-06, CU-04, CU-05, CU-07 y los comandos | [ver](img/12_Procesar_Turno.png) |
| 13 | `Validar_Jugada` | CU-06 | [ver](img/13_Validar_Jugada.png) |
| 14 | `Buscar_Palabra_Repetida` | CU-06 (apoyo) | [ver](img/14_Buscar_Palabra_Repetida.png) |
| 15 | `Procesar_Letra` | CU-04 | [ver](img/15_Procesar_Letra.png) |
| 16 | `Arriesgar_Palabra` | CU-05 | [ver](img/16_Arriesgar_Palabra.png) |
| 17 | `Evaluar_Fin` | CU-07 | [ver](img/17_Evaluar_Fin.png) |
| 18 | `Mostrar_Resultado` | CU-07 | [ver](img/18_Mostrar_Resultado.png) |
| 19 | `Preguntar_Jugar_De_Nuevo` | Regla 8 | [ver](img/19_Preguntar_Jugar_De_Nuevo.png) |

![Diagrama principal](img/00_main.png)

## Cómo leer los diagramas

- **Rectángulo**: asignación (`errores ← errores + 1`) o llamada a un subdiagrama (rectángulo con flecha a la derecha).
- **Paralelogramo**: entrada (`GET`) o salida (`PUT`).
- **Rombo**: decisión; la rama **Yes** va a la izquierda y la **No** a la derecha.
- **Loop**: RAPTOR ejecuta lo que está antes del rombo, sale por **Yes** cuando la condición se cumple y, si no, ejecuta lo de abajo y vuelve a empezar.

## Notas de diseño

- Se usa el modo *Novice* de RAPTOR: los subdiagramas no tienen parámetros y comparten las variables (por ejemplo `palabra`, `errores`, `jugada`).
- Los textos que RAPTOR interpreta (salidas y condiciones) van sin tildes ni Ñ para evitar problemas de codificación; las tildes del jugador se convierten con códigos ASCII en `Quitar_Tildes` (por ejemplo, á = 225 → A = 65).
- Las palabras están en `Elegir_Categoria`, separadas por comas. `Seleccionar_Palabra` cuenta las comas para saber cuántas hay y `Extraer_Palabra` copia la palabra número *n* letra por letra.
