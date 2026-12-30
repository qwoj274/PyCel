class Coordinates:
    def __init__(self, row: int, column: int):
        if row == 0 or column == 0:
            raise AttributeError("row and column both must be greater than 0")
        self.row = row
        self.column = column

    @classmethod
    def from_string(cls, coord: str):
        coord = coord.strip().upper()
        if (len(coord) != 2 or not coord[0].isalpha() or not coord[1].isnumeric()):
            raise AttributeError("invalid input string format (must be 2 symbols with letter A-Z (a-z) and number, e.g. \"A2\")")
        row = int(coord[1])
        column = ord(coord[0]) - 64
        return cls(row, column)

    def __str__(self) -> str:
        return f"{chr(self.column + 64)}{self.row}"


class Equation:
    ...


class EquationParser:
    @staticmethod
    def parse(equation: str):
        equation = equation.strip()
        if (equation[0] != "="):
            raise ValueError("equation must be start with \"=\" symbol")

        ...
    

class TableCell:
    def __init__(self, object: float | Equation):
        self.value = object


class Row:
    def __init__(self, size: int):
        self.size: int = size
        self.content: tuple[TableCell] = tuple(TableCell(0) for i in range(size))

    def get(self, idx: int):
        if idx > self.size:
            raise IndexError("given index is out of table row size")
        return self.content[idx].value

    def set(self, idx: int, value: float | Equation):
        if idx > self.size:
            raise IndexError("given index is out of table row size")
        self.content[idx].value = value


class Table:
    def __init__(self, rows: int, columns: int):
        self.rows = rows
        self.columns = columns
        self.content: tuple[Row] = tuple(Row(columns) for i in range(rows))


    def get(self, row: int, col: int):
        if (row > self.rows or col > self.columns):
            raise IndexError("given coordinates are out of table size")
        return self.content[row].get(col)

    def set(self, row: int, col: int, value: float | Equation):
        if (row > self.rows or col > self.columns):
            raise IndexError("given coordinates are out of table size")
        self.content[row].set(col, value)



# if __name__ == "__main__":
#     table = Table(3, 3)
#     table.set(0, 0, 1)
#     table.set(1, 1, 1)
#     table.set(2, 2, 1)
#     for i in range(table.rows):
#         for j in range(table.columns):
#             print(str(table.get(i, j)) + " | ", end='')
#         print()