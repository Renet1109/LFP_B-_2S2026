import os

from tablero import Tablero
from jugador import Jugador
from intento import Intento


class SistemaNumerix:
    def __init__(self):
        self.tableros = {}
        self.jugadores = {}
        self.intentos = []

    # ---------------------------------------------------------
    # CARGA DE ARCHIVOS
    # ---------------------------------------------------------

    def cargar_sudokus(self, ruta_archivo):
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                lineas = archivo.readlines()

            self.tableros.clear()

            for linea in lineas:
                linea = linea.strip()

                if linea == "":
                    continue

                datos = linea.split(",")

                if len(datos) != 3:
                    print("Se encontró una línea con formato incorrecto.")
                    continue

                id_sudoku = int(datos[0])
                dificultad = datos[1]
                cadena_tablero = datos[2]

                if len(cadena_tablero) != 81:
                    print(
                        f"El sudoku {id_sudoku} no tiene 81 caracteres."
                    )
                    continue

                if not cadena_tablero.isdigit():
                    print(
                        f"El sudoku {id_sudoku} contiene "
                        "caracteres inválidos."
                    )
                    continue

                tablero = Tablero(
                    id_sudoku,
                    dificultad,
                    cadena_tablero
                )

                self.tableros[id_sudoku] = tablero

            print(f"Sudokus cargados: {len(self.tableros)}")

        except FileNotFoundError:
            print("No se encontró el archivo de sudokus.")

        except ValueError:
            print(
                "El archivo de sudokus contiene "
                "datos numéricos inválidos."
            )

        except Exception as error:
            print(f"Error al cargar sudokus: {error}")

    def cargar_jugadores(self, ruta_archivo):
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                lineas = archivo.readlines()

            self.jugadores.clear()

            for linea in lineas:
                linea = linea.strip()

                if linea == "":
                    continue

                datos = linea.split(",")

                if len(datos) != 4:
                    print(
                        "Se encontró un jugador "
                        "con formato incorrecto."
                    )
                    continue

                carnet = int(datos[0])
                nombre = datos[1]
                apellido = datos[2]
                nivel = datos[3]

                jugador = Jugador(
                    carnet,
                    nombre,
                    apellido,
                    nivel
                )

                self.jugadores[carnet] = jugador

            print(f"Jugadores cargados: {len(self.jugadores)}")

        except FileNotFoundError:
            print("No se encontró el archivo de jugadores.")

        except ValueError:
            print(
                "El archivo de jugadores contiene "
                "datos numéricos inválidos."
            )

        except Exception as error:
            print(f"Error al cargar jugadores: {error}")

    def cargar_intentos(self, ruta_archivo):
        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                lineas = archivo.readlines()

            self.intentos.clear()

            for linea in lineas:
                linea = linea.strip()

                if linea == "":
                    continue

                datos = linea.split(",")

                if len(datos) != 5:
                    print(
                        "Se encontró un intento "
                        "con formato incorrecto."
                    )
                    continue

                carnet = int(datos[0])
                id_sudoku = int(datos[1])
                solucion = datos[2]
                tiempo_segundos = int(datos[3])
                fecha = datos[4]

                if len(solucion) != 81:
                    print(
                        "Se encontró una solución "
                        "que no tiene 81 caracteres."
                    )
                    continue

                if not solucion.isdigit():
                    print(
                        "Se encontró una solución "
                        "con caracteres inválidos."
                    )
                    continue

                intento = Intento(
                    carnet,
                    id_sudoku,
                    solucion,
                    tiempo_segundos,
                    fecha
                )

                self.intentos.append(intento)

            print(f"Intentos cargados: {len(self.intentos)}")

        except FileNotFoundError:
            print("No se encontró el archivo de intentos.")

        except ValueError:
            print(
                "El archivo de intentos contiene "
                "datos numéricos inválidos."
            )

        except Exception as error:
            print(f"Error al cargar intentos: {error}")

    # ---------------------------------------------------------
    # VALIDACIÓN DEL SUDOKU
    # ---------------------------------------------------------

    def validar_grupo(self, numeros):
        valores_validos = {1, 2, 3, 4, 5, 6, 7, 8, 9}

        return set(numeros) == valores_validos

    def contar_filas_validas(self, matriz):
        filas_validas = 0

        for fila in matriz:
            if self.validar_grupo(fila):
                filas_validas += 1

        return filas_validas

    def contar_columnas_validas(self, matriz):
        columnas_validas = 0

        for columna in range(9):
            valores_columna = []

            for fila in range(9):
                valores_columna.append(
                    matriz[fila][columna]
                )

            if self.validar_grupo(valores_columna):
                columnas_validas += 1

        return columnas_validas

    def contar_cajas_validas(self, matriz):
        cajas_validas = 0

        for inicio_fila in range(0, 9, 3):
            for inicio_columna in range(0, 9, 3):
                valores_caja = []

                for fila in range(
                    inicio_fila,
                    inicio_fila + 3
                ):
                    for columna in range(
                        inicio_columna,
                        inicio_columna + 3
                    ):
                        valores_caja.append(
                            matriz[fila][columna]
                        )

                if self.validar_grupo(valores_caja):
                    cajas_validas += 1

        return cajas_validas

    def validar_pistas(self, tablero_original, solucion):
        for fila in range(9):
            for columna in range(9):
                valor_original = tablero_original[fila][columna]
                valor_solucion = solucion[fila][columna]

                if valor_original != 0:
                    if valor_original != valor_solucion:
                        return False

        return True

    def calcular_porcentaje_validez(self, matriz):
        filas_validas = self.contar_filas_validas(matriz)
        columnas_validas = self.contar_columnas_validas(matriz)
        cajas_validas = self.contar_cajas_validas(matriz)

        total_validas = (
            filas_validas
            + columnas_validas
            + cajas_validas
        )

        porcentaje = (total_validas / 27) * 100

        return porcentaje

    def calificar_intento(self, intento):
        tablero = self.tableros.get(intento.id_sudoku)

        if tablero is None:
            return False

        porcentaje = self.calcular_porcentaje_validez(
            intento.matriz
        )

        pistas_correctas = self.validar_pistas(
            tablero.matriz,
            intento.matriz
        )

        intento.porcentaje_validez = porcentaje
        intento.pistas_respetadas = pistas_correctas

        intento.resuelto_correctamente = (
            porcentaje == 100
            and pistas_correctas
        )

        return True

    def validar_todos_los_intentos(self):
        if len(self.tableros) == 0:
            print("Primero debe cargar los sudokus.")
            return

        if len(self.jugadores) == 0:
            print("Primero debe cargar los jugadores.")
            return

        if len(self.intentos) == 0:
            print("Primero debe cargar los intentos.")
            return

        cantidad_validados = 0

        for intento in self.intentos:
            if intento.carnet not in self.jugadores:
                print(
                    f"No existe el jugador con carnet "
                    f"{intento.carnet}."
                )
                continue

            if intento.id_sudoku not in self.tableros:
                print(
                    f"No existe el sudoku con id "
                    f"{intento.id_sudoku}."
                )
                continue

            if self.calificar_intento(intento):
                cantidad_validados += 1

        print(
            f"Intentos validados correctamente: "
            f"{cantidad_validados}"
        )

    # ---------------------------------------------------------
    # MÉTRICAS
    # ---------------------------------------------------------

    def calcular_tiempo_promedio(self, lista_intentos):
        if len(lista_intentos) == 0:
            return 0

        suma_tiempos = 0

        for intento in lista_intentos:
            suma_tiempos += intento.tiempo_segundos

        promedio = suma_tiempos / len(lista_intentos)

        return promedio

    def calcular_tasa_exito(self, lista_intentos):
        if len(lista_intentos) == 0:
            return 0

        intentos_correctos = 0

        for intento in lista_intentos:
            if intento.resuelto_correctamente:
                intentos_correctos += 1

        tasa_exito = (
            intentos_correctos / len(lista_intentos)
        ) * 100

        return tasa_exito

    def calcular_validez_promedio(self, lista_intentos):
        if len(lista_intentos) == 0:
            return 0

        suma_porcentajes = 0

        for intento in lista_intentos:
            suma_porcentajes += intento.porcentaje_validez

        promedio = (
            suma_porcentajes / len(lista_intentos)
        )

        return promedio

    # ---------------------------------------------------------
    # FUNCIONES AUXILIARES PARA REPORTES
    # ---------------------------------------------------------

    def obtener_intentos_sudoku(self, id_sudoku):
        resultado = []

        for intento in self.intentos:
            if intento.id_sudoku == id_sudoku:
                resultado.append(intento)

        return resultado

    def obtener_intentos_jugador(self, carnet):
        resultado = []

        for intento in self.intentos:
            if intento.carnet == carnet:
                resultado.append(intento)

        return resultado

    def asegurar_carpeta_reportes(self):
        if not os.path.exists("reportes"):
            os.makedirs("reportes")

    def encabezado_html(self, titulo):
        return f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{titulo}</title>

    <style>
        body {{
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 30px;
        }}

        h1 {{
            text-align: center;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            background-color: white;
        }}

        th, td {{
            border: 1px solid #999;
            padding: 10px;
            text-align: center;
        }}

        th {{
            background-color: #333;
            color: white;
        }}

        tr:nth-child(even) {{
            background-color: #eeeeee;
        }}
    </style>
</head>
<body>

<h1>{titulo}</h1>
"""

    # ---------------------------------------------------------
    # REPORTE 1
    # RESUMEN POR SUDOKU
    # ---------------------------------------------------------

    def generar_reporte_sudokus(self):
        if len(self.tableros) == 0:
            print("Primero debe cargar los sudokus.")
            return

        if len(self.intentos) == 0:
            print("Primero debe cargar los intentos.")
            return

        self.validar_todos_los_intentos()
        self.asegurar_carpeta_reportes()

        ruta = "reportes/resumen_sudokus.html"

        try:
            with open(
                ruta,
                "w",
                encoding="utf-8"
            ) as archivo:

                html = self.encabezado_html(
                    "Reporte 1 - Resumen por Sudoku"
                )

                html += """
<table>
    <tr>
        <th>ID Sudoku</th>
        <th>Dificultad</th>
        <th>Cantidad de Intentos</th>
        <th>Tiempo Promedio</th>
        <th>Tasa de Éxito</th>
    </tr>
"""

                for id_sudoku, tablero in self.tableros.items():
                    intentos_sudoku = (
                        self.obtener_intentos_sudoku(
                            id_sudoku
                        )
                    )

                    cantidad = len(intentos_sudoku)

                    tiempo_promedio = (
                        self.calcular_tiempo_promedio(
                            intentos_sudoku
                        )
                    )

                    tasa_exito = (
                        self.calcular_tasa_exito(
                            intentos_sudoku
                        )
                    )

                    html += f"""
    <tr>
        <td>{id_sudoku}</td>
        <td>{tablero.dificultad}</td>
        <td>{cantidad}</td>
        <td>{tiempo_promedio:.2f} segundos</td>
        <td>{tasa_exito:.2f}%</td>
    </tr>
"""

                html += """
</table>
</body>
</html>
"""

                archivo.write(html)

            print(
                "Reporte generado correctamente: "
                "reportes/resumen_sudokus.html"
            )

        except Exception as error:
            print(
                f"Error al generar el reporte "
                f"de sudokus: {error}"
            )

    # ---------------------------------------------------------
    # REPORTE 2
    # RENDIMIENTO POR JUGADOR
    # ---------------------------------------------------------

    def generar_reporte_jugadores(self):
        if len(self.jugadores) == 0:
            print("Primero debe cargar los jugadores.")
            return

        if len(self.intentos) == 0:
            print("Primero debe cargar los intentos.")
            return

        self.validar_todos_los_intentos()
        self.asegurar_carpeta_reportes()

        ruta = "reportes/rendimiento_jugadores.html"

        try:
            with open(
                ruta,
                "w",
                encoding="utf-8"
            ) as archivo:

                html = self.encabezado_html(
                    "Reporte 2 - Rendimiento por Jugador"
                )

                html += """
<table>
    <tr>
        <th>Carnet</th>
        <th>Nombre Completo</th>
        <th>Nivel</th>
        <th>Tableros Intentados</th>
        <th>Validez Promedio</th>
        <th>Tiempo Promedio</th>
        <th>Resueltos Perfectamente</th>
    </tr>
"""

                for carnet, jugador in self.jugadores.items():
                    intentos_jugador = (
                        self.obtener_intentos_jugador(
                            carnet
                        )
                    )

                    cantidad = len(intentos_jugador)

                    validez_promedio = (
                        self.calcular_validez_promedio(
                            intentos_jugador
                        )
                    )

                    tiempo_promedio = (
                        self.calcular_tiempo_promedio(
                            intentos_jugador
                        )
                    )

                    perfectos = 0

                    for intento in intentos_jugador:
                        if intento.resuelto_correctamente:
                            perfectos += 1

                    nombre_completo = (
                        jugador.obtener_nombre_completo()
                    )

                    html += f"""
    <tr>
        <td>{carnet}</td>
        <td>{nombre_completo}</td>
        <td>{jugador.nivel}</td>
        <td>{cantidad}</td>
        <td>{validez_promedio:.2f}%</td>
        <td>{tiempo_promedio:.2f} segundos</td>
        <td>{perfectos}</td>
    </tr>
"""

                html += """
</table>
</body>
</html>
"""

                archivo.write(html)

            print(
                "Reporte generado correctamente: "
                "reportes/rendimiento_jugadores.html"
            )

        except Exception as error:
            print(
                f"Error al generar el reporte "
                f"de jugadores: {error}"
            )

    # ---------------------------------------------------------
    # REPORTE 3
    # TOP 10 MEJORES TIEMPOS
    # ---------------------------------------------------------

    def generar_reporte_top_10(self):
        if len(self.intentos) == 0:
            print("Primero debe cargar los intentos.")
            return

        self.validar_todos_los_intentos()
        self.asegurar_carpeta_reportes()

        intentos_correctos = []

        for intento in self.intentos:
            if intento.resuelto_correctamente:
                intentos_correctos.append(intento)

        intentos_correctos.sort(
            key=lambda intento: intento.tiempo_segundos
        )

        top_10 = intentos_correctos[:10]

        ruta = "reportes/top_10_tiempos.html"

        try:
            with open(
                ruta,
                "w",
                encoding="utf-8"
            ) as archivo:

                html = self.encabezado_html(
                    "Reporte 3 - Top 10 Mejores Tiempos"
                )

                html += """
<table>
    <tr>
        <th>Posición</th>
        <th>Carnet</th>
        <th>Nombre Completo</th>
        <th>ID Sudoku</th>
        <th>Dificultad</th>
        <th>Tiempo</th>
    </tr>
"""

                posicion = 1

                for intento in top_10:
                    jugador = self.jugadores.get(
                        intento.carnet
                    )

                    tablero = self.tableros.get(
                        intento.id_sudoku
                    )

                    if jugador is None or tablero is None:
                        continue

                    nombre_completo = (
                        jugador.obtener_nombre_completo()
                    )

                    html += f"""
    <tr>
        <td>{posicion}</td>
        <td>{intento.carnet}</td>
        <td>{nombre_completo}</td>
        <td>{intento.id_sudoku}</td>
        <td>{tablero.dificultad}</td>
        <td>{intento.tiempo_segundos} segundos</td>
    </tr>
"""

                    posicion += 1

                html += """
</table>
</body>
</html>
"""

                archivo.write(html)

            print(
                "Reporte generado correctamente: "
                "reportes/top_10_tiempos.html"
            )

        except Exception as error:
            print(
                f"Error al generar el reporte "
                f"Top 10: {error}"
            )