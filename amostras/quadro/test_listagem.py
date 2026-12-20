import unittest
from listagem import formatar


class TestQuadro(unittest.TestCase):
    def test_vazio(self):
        self.assertEqual(formatar(0, []), "Em aberto (0 de 0)")
