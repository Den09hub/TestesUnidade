import unittest
from classificar_desempenho import classificar_aluno

class TestClassificarAluno(unittest.TestCase):

    def test_aluno_aprovado(self):
        self.assertEqual(classificar_aluno([8.0, 7.5, 9.0]), "Aprovado")

    def test_aluno_recuperacao(self):
        self.assertEqual(classificar_aluno([5.0, 4.5, 6.0]), "Recuperacao")

    def test_aluno_reprovado(self):
        self.assertEqual(classificar_aluno([2.0, 3.5, 1.0]), "Reprovado")

    def test_lista_vazia(self):
        with self.assertRaises(ValueError) as contexto:
            classificar_aluno([])
        self.assertEqual(str(contexto.exception), "Notas inválidas")

    def test_nota_menor_que_zero(self):
        with self.assertRaises(ValueError) as contexto:
            classificar_aluno([5.0, -1.0, 6.0])
        self.assertEqual(str(contexto.exception), "Notas inválidas")

    def test_nota_maior_que_dez(self):
        with self.assertRaises(ValueError) as contexto:
            classificar_aluno([10.0, 11.0, 9.0])
        self.assertEqual(str(contexto.exception), "Notas inválidas")

if __name__ == '__main__':
    unittest.main()
