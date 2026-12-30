from .table_classes import Table

class Engine:
    def __init__(self, content: str):
        self.raw_content: str = content
        self._table = self._create_table(self.raw_content)
        if (self._table is None):
            raise ValueError("provided content is not valid!")

    def compile(self) -> str:
        pass

    def get_table(self) -> Table:
        self._create_table(self.raw_content)
        return self._table

    def _create_table(self, content: str) -> Table | None:
        lines = content.split('\n')
        suspected_length = len(lines[0].split(','))
        table = Table(len(lines), suspected_length)

        for row, line in enumerate(lines):
            row_elements = [i.strip() for i in line.split(',')]
            if (suspected_length != len(row_elements)):
                return None
            
            for col, cell in enumerate(row_elements):
                # TODO: add cell (string) parsing and cast it to float/Equation, then add to the table
                value = float(cell) if cell.isnumeric() else 0
                table.set(row, col, value)
        return table
