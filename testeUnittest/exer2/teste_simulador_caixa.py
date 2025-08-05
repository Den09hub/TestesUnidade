import unittest
from simulador_caixa import sacar

class TestSacar(unittest.TestCase):

    def test_saque_com_uma_nota(self):
        self.assertEqual(sacar(100), {100: 1})

    def test_saque_varias_notas(self):
        self.assertEqual(sacar(180), {100: 1, 50: 1, 20: 1, 10: 1})

    def test_saque_valor_pequeno(self):
        self.assertEqual(sacar(30), {20: 1, 10: 1})

    def test_saque_valor_minimo(self):
        self.assertEqual(sacar(10), {10: 1})

    def test_valor_zero(self):
        with self.assertRaises(ValueError) as contexto:
            sacar(0)
        self.assertEqual(str(contexto.exception), "Valor inválido para saque")

    def test_valor_negativo(self):
        with self.assertRaises(ValueError) as contexto:
            sacar(-50)
        self.assertEqual(str(contexto.exception), "Valor inválido para saque")

    def test_valor_nao_multiplo_de_10(self):
        with self.assertRaises(ValueError) as contexto:
            sacar(125)
        self.assertEqual(str(contexto.exception), "Somente valores multiplos de 10 são permitidos")

if __name__ == '__main__':
    unittest.main()
