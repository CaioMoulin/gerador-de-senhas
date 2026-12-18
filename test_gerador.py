"""
Testes automáticos do gerador de senhas.
Como rodar:  python test_gerador.py
Cada função "test_..." verifica uma coisa. Se algo estiver errado, o teste falha.
"""
import unittest
import gerador_senhas as g


class TestGerador(unittest.TestCase):

    def test_tamanho_correto(self):
        for tamanho in (4, 12, 50):
            self.assertEqual(len(g.gerar_senha(tamanho)), tamanho)

    def test_tem_um_de_cada_grupo(self):
        # repetimos 200 vezes porque o sorteio muda a cada vez
        for _ in range(200):
            s = g.gerar_senha(8)
            self.assertTrue(any(c in g.MINUSCULAS for c in s))
            self.assertTrue(any(c in g.MAIUSCULAS for c in s))
            self.assertTrue(any(c in g.NUMEROS for c in s))
            self.assertTrue(any(c in g.SIMBOLOS for c in s))

    def test_so_minusculas(self):
        s = g.gerar_senha(30, usar_maiusculas=False, usar_numeros=False, usar_simbolos=False)
        self.assertTrue(s.islower() and s.isalpha())

    def test_evita_parecidos(self):
        for _ in range(100):
            s = g.gerar_senha(40, evitar_parecidos=True)
            for c in s:
                self.assertNotIn(c, g.PARECIDOS)

    def test_tamanho_pequeno_demais(self):
        with self.assertRaises(ValueError):
            g.gerar_senha(3)

    def test_senhas_diferentes(self):
        self.assertNotEqual(g.gerar_senha(20), g.gerar_senha(20))

    def test_frase(self):
        partes = g.gerar_frase(4).split("-")
        self.assertEqual(len(partes), 5)       # 4 palavras + 1 número
        self.assertTrue(partes[-1].isdigit())

    def test_entropia_da_frase_e_honesta(self):
        # 6 palavras de uma lista curta valem bem menos que contar letra por letra
        frase = g.gerar_frase(6)
        self.assertLess(g.entropia_da_frase(6), g.calcular_entropia(frase))
        self.assertEqual(len(set(g.PALAVRAS)), len(g.PALAVRAS))  # sem palavras repetidas

    def test_forca(self):
        self.assertEqual(g.classificar_forca(g.calcular_entropia("abc")), "Fraca")
        self.assertEqual(g.classificar_forca(g.calcular_entropia(g.gerar_senha(24))), "Muito forte")
        self.assertEqual(g.calcular_entropia(""), 0.0)


if __name__ == "__main__":
    unittest.main()
