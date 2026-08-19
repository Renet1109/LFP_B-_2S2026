# Manual Técnico

## 1. Descripción general

El programa Numerix fue desarrollado en Python para cargar información de tableros de Sudoku, jugadores e intentos de resolución.

El sistema valida los intentos realizados por los jugadores y genera reportes en formato HTML.

## 2. Requerimientos técnicos

Para ejecutar el programa se necesita:

* Python 3.x
* Visual Studio Code, PyCharm, IDLE o equivalente
* Terminal o consola
* Sistema operativo compatible con Python

## 3. Estructura del programa

El proyecto contiene los siguientes archivos principales:

### main.py

Contiene el menú principal del programa y permite seleccionar las diferentes opciones del sistema.

### tablero.py

Contiene la clase `Tablero`.

Esta clase almacena:

* Identificador del Sudoku.
* Dificultad.
* Cadena original del tablero.
* Matriz de 9x9.

### jugador.py

Contiene la clase `Jugador`.

Almacena:

* Carnet.
* Nombre.
* Apellido.
* Nivel.

### intento.py

Contiene la clase `Intento`.

Almacena:

* Carnet del jugador.
* ID del Sudoku.
* Solución propuesta.
* Tiempo utilizado.
* Fecha.
* Porcentaje de validez.
* Resultado de la validación.

### sistema.py

Contiene la clase `SistemaNumerix`.

Esta clase se encarga de:

* Cargar archivos.
* Separar los datos mediante `split(",")`.
* Crear los objetos del sistema.
* Validar los intentos.
* Calcular métricas.
* Generar los reportes HTML.

## 4. Archivos de entrada

El programa utiliza tres archivos:

### sudokus.lfp

Formato:

```text
id_sudoku,dificultad,tablero
```

### jugadores.lfp

Formato:

```text
carnet,nombre,apellido,nivel
```

### intentos.lfp

Formato:

```text
carnet,id_sudoku,solucion,tiempo_segundos,fecha
```

## 5. Representación del Sudoku

Los tableros y las soluciones se reciben como cadenas de 81 caracteres.

El programa convierte cada cadena en una matriz de 9 filas y 9 columnas.

Ejemplo:

```text
[1, 2, 3, 4, 5, 6, 7, 8, 9]
[4, 5, 6, 7, 8, 9, 1, 2, 3]
...
```

## 6. Validación

El sistema valida tres elementos del Sudoku:

* 9 filas.
* 9 columnas.
* 9 cajas de 3x3.

En total se validan 27 grupos.

Cada grupo debe contener los números del 1 al 9 sin repetirse.

## 7. Validación de filas

Pseudocódigo:

```text
filas_validas = 0

PARA cada fila de la matriz
    SI la fila contiene los números del 1 al 9
        filas_validas = filas_validas + 1
    FIN SI
FIN PARA
```

## 8. Validación de columnas

Pseudocódigo:

```text
columnas_validas = 0

PARA columna desde 0 hasta 8
    crear lista vacía

    PARA fila desde 0 hasta 8
        agregar matriz[fila][columna]
    FIN PARA

    SI la columna contiene los números del 1 al 9
        columnas_validas = columnas_validas + 1
    FIN SI
FIN PARA
```

## 9. Validación de cajas 3x3

Las cajas comienzan en las posiciones:

```text
(0,0) (0,3) (0,6)
(3,0) (3,3) (3,6)
(6,0) (6,3) (6,6)
```

Pseudocódigo:

```text
PARA inicio_fila en 0, 3, 6
    PARA inicio_columna en 0, 3, 6

        crear lista para la caja

        recorrer 3 filas
        recorrer 3 columnas

        agregar cada valor a la lista

        validar la caja
    FIN PARA
FIN PARA
```

## 10. Validación de pistas

Las celdas diferentes de cero en el tablero original representan pistas.

El jugador no puede cambiar estas posiciones.

Si alguna pista original cambia, el intento no se considera completamente correcto.

## 11. Porcentaje de validez

El porcentaje se calcula con:

```text
(filas válidas + columnas válidas + cajas válidas)
--------------------------------------------------- x 100
                         27
```

Un intento se considera resuelto correctamente cuando:

* Tiene 100% de validez.
* Todas las pistas originales fueron respetadas.

## 12. Métricas

El sistema calcula:

* Tiempo promedio.
* Porcentaje de validez promedio.
* Tasa de éxito.
* Cantidad de intentos.
* Cantidad de tableros resueltos correctamente.

## 13. Reportes

El sistema genera tres reportes HTML:

1. Resumen por Sudoku.
2. Rendimiento por Jugador.
3. Top 10 Mejores Tiempos.

Los reportes se guardan dentro de la carpeta:

```text
Practica1/reportes
```
