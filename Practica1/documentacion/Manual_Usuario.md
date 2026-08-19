# Manual de Usuario

## 1. Descripción

Numerix es un programa de consola desarrollado en Python para cargar y analizar intentos de resolución de Sudoku.

## 2. Ejecutar el programa

Abrir una terminal dentro de la carpeta:

```text
Practica1
```

Ejecutar:

```bash
python main.py
```

En Windows también puede utilizarse:

```bash
python .\main.py
```

## 3. Menú principal

Al ejecutar el programa aparecerán las siguientes opciones:

```text
1. Cargar archivo de sudokus
2. Cargar archivo de jugadores
3. Cargar archivo de intentos
4. Validar y calificar intentos
5. Generar Reporte: Resumen por Sudoku
6. Generar Reporte: Rendimiento por Jugador
7. Generar Reporte: Top 10 Mejores Tiempos
8. Salir
```

## 4. Cargar los Sudokus

Seleccionar:

```text
1
```

Cuando el programa solicite la ruta, ingresar:

```text
archivos/sudokus.lfp
```

Si el archivo se carga correctamente aparecerá un mensaje indicando la cantidad de sudokus cargados.

## 5. Cargar los Jugadores

Seleccionar:

```text
2
```

Ingresar:

```text
archivos/jugadores.lfp
```

El programa mostrará la cantidad de jugadores cargados.

## 6. Cargar los Intentos

Seleccionar:

```text
3
```

Ingresar:

```text
archivos/intentos.lfp
```

El programa mostrará la cantidad de intentos cargados.

## 7. Validar los Intentos

Después de cargar los tres archivos seleccionar:

```text
4
```

El programa validará los intentos de acuerdo con:

* Filas del Sudoku.
* Columnas del Sudoku.
* Cajas de 3x3.
* Pistas originales.

Al finalizar mostrará la cantidad de intentos validados.

## 8. Generar Reporte por Sudoku

Seleccionar:

```text
5
```

El programa generará:

```text
reportes/resumen_sudokus.html
```

## 9. Generar Reporte por Jugador

Seleccionar:

```text
6
```

Se generará:

```text
reportes/rendimiento_jugadores.html
```

## 10. Generar Top 10

Seleccionar:

```text
7
```

Se generará:

```text
reportes/top_10_tiempos.html
```

## 11. Salir

Seleccionar:

```text
8
```

El programa cerrará el menú.

## 12. Orden recomendado de uso

Se recomienda utilizar las opciones en este orden:

```text
1
2
3
4
5
6
7
8
```

Primero se cargan los tres archivos, luego se validan los intentos y finalmente se generan los reportes.

## 13. Capturas de pantalla

Agregar capturas del programa mostrando:

* Menú principal.
* Carga de los tres archivos.
* Validación de intentos.
* Generación de los tres reportes.
