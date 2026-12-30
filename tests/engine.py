import unittest
from src.pycel import Engine

class TestEngine(unittest.TestCase):
    def setUp(self):
        self.common_engine = Engine("1, 2\n4, 5\n7, 8")
        self.empty_engine = Engine(",,,,\n,,,,\n,,,,\n,,,,\n,,,,\n,,,,")

    def test_invalid_table(self):
        def create_invalid():
            invalid_table = "1, 2, 3\n4, 5\n6, 7, 8"
            _ = Engine(invalid_table)
        self.assertRaises(ValueError, create_invalid)

    def test_table_is_not_none(self):
        self.assertIsNotNone(self.common_engine.get_table())
        self.assertIsNotNone(self.empty_engine.get_table())

    def test_common_engine_rows_and_columns(self):
        table = self.common_engine.get_table()
        self.assertEqual(table.rows, 3)
        self.assertEqual(table.columns, 2)

    def test_common_engine_get_cell(self):
        table = self.common_engine.get_table()
        self.assertEqual(table.get(0, 0), 1)
        self.assertEqual(table.get(0, 1), 2)

    def test_common_engine_set_cell(self):
        table = self.empty_engine.get_table()
        table.set(0, 0, 999)
        self.assertEqual(table.get(0, 0), 999)

    def test_empty_engine_rows_and_columns(self):
        table = self.empty_engine.get_table()
        self.assertEqual(table.rows, 6)
        self.assertEqual(table.columns, 5)

    def test_empty_engine_get_cell(self):
        table = self.empty_engine.get_table()
        self.assertEqual(table.get(0, 0), 0)
        self.assertEqual(table.get(3, 4), 0)

    def test_empty_engine_set_cell(self):
        table = self.empty_engine.get_table()
        table.set(0, 0, 999)
        self.assertEqual(table.get(0, 0), 999)