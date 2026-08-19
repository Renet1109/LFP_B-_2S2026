class Intento:
    def __init__(
        self,
        carnet,
        id_sudoku,
        solucion,
        tiempo_segundos,
        fecha
    ):
        self.carnet = carnet
        self.id_sudoku = id_sudoku
        self.solucion = solucion
        self.tiempo_segundos = tiempo_segundos
        self.fecha = fecha

        self.matriz = self.convertir_a_matriz(solucion)

        self.porcentaje_validez = 0.0
        self.pistas_respetadas = False
        self.resuelto_correctamente = False

    def convertir_a_matriz(self, cadena):
        matriz = []

        for fila in range(9):
            fila_matriz = []

            for columna in range(9):
                posicion = fila * 9 + columna
                numero = int(cadena[posicion])
                fila_matriz.append(numero)

            matriz.append(fila_matriz)

        return matriz