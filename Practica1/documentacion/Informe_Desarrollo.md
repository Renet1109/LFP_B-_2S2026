# Informe de Desarrollo

## Implementación

El programa fue desarrollado en Python utilizando Programación Orientada a Objetos.

Se utilizaron las clases:

* `Tablero`
* `Jugador`
* `Intento`
* `SistemaNumerix`

El sistema carga los archivos `sudokus.lfp`, `jugadores.lfp` e `intentos.lfp`.

## Validación

Los tableros se convierten en matrices de 9x9.

Se validan:

* Filas.
* Columnas.
* Cajas de 3x3.
* Pistas originales.

El porcentaje de validez se calcula utilizando los 27 grupos del Sudoku.

## Métricas y reportes

El programa calcula:

* Tiempo promedio.
* Porcentaje de validez.
* Tasa de éxito.

También genera tres reportes HTML:

* Resumen por Sudoku.
* Rendimiento por Jugador.
* Top 10 mejores tiempos.

## Dificultades encontradas

La parte más complicada fue la validación de las matrices, especialmente las cajas de 3x3.

También fue necesario relacionar correctamente los datos de jugadores, Sudokus e intentos.

## Solución

Se utilizaron ciclos para recorrer filas, columnas y cajas.

Los jugadores y Sudokus se guardaron en diccionarios y los intentos en una lista.

## Pruebas

Se comprobó:

* Carga de los tres archivos.
* Validación de intentos.
* Funcionamiento del menú.
* Generación de los tres reportes HTML.

## Capturas

Agregar capturas del menú, carga de archivos, validación y reportes generados.

## Conclusión

La práctica permitió aplicar POO, manejo de archivos, matrices, ciclos, condicionales y generación de reportes en Python.
