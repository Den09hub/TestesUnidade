import unittest
from validador_cpf import validar_cpf

class TestValidarCPF(unittest.TestCase):

    def test_cpf_valido_sem_pontuacao(self):
        self.assertTrue(validar_cpf("52998224725"))

    def test_cpf_valido_com_pontuacao(self):
        self.assertTrue(validar_cpf("529.982.247-25"))

    def test_cpf_invalido_digito_errado(self):
        self.assertFalse(validar_cpf("52998224726"))

    def test_cpf_com_digitos_repetidos(self):
        self.assertFalse(validar_cpf("11111111111"))

    def test_cpf_curto(self):
        self.assertFalse(validar_cpf("123"))

    def test_cpf_longo(self):
        self.assertFalse(validar_cpf("52998224725123"))

    def test_cpf_com_letras(self):
        self.assertFalse(validar_cpf("abc98224725"))

    def test_cpf_vazio(self):
        self.assertFalse(validar_cpf(""))

if __name__ == '__main__':
    unittest.main()
