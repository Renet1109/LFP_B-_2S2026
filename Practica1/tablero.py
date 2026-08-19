class Tablero:
    def __init__(self, id_sudoku, dificultad, cadena_tablero):
        self.id_sudoku = id_sudoku
        self.dificultad = dificultad
        self.cadena_tablero = cadena_tablero
        self.matriz = self.convertir_a_matriz(cadena_tablero)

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