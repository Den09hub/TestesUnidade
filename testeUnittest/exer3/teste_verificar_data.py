import unittest
from verificar_data import data_valida

class TestDataValida(unittest.TestCase):

    def test_data_valida_padrao(self):
        self.assertTrue(data_valida(31, 1, 2024))

    def test_fevereiro_ano_bissexto(self):
        self.assertTrue(data_valida(29, 2, 2024))

    def test_fevereiro_ano_nao_bissexto(self):
        self.assertFalse(data_valida(29, 2, 2023))

    def test_mes_invalido_maior(self):
        self.assertFalse(data_valida(10, 13, 2023))

    def test_mes_invalido_menor(self):
        self.assertFalse(data_valida(15, 0, 2023))

    def test_dia_maior_que_o_mes_permite(self):
        self.assertFalse(data_valida(31, 4, 2023))

    def test_dia_menor_que_um(self):
        self.assertFalse(data_valida(0, 5, 2023))

    def test_fevereiro_com_28_dias_ok(self):
        self.assertTrue(data_valida(28, 2, 2023))

if __name__ == '__main__':
    unittest.main()
