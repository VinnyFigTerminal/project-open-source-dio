import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from trilha import ler_aulas, main, markdown, planejar


class TestTrilha(unittest.TestCase):
    sexta = date(2026, 12, 11)
    segunda = date(2026, 12, 14)

    def test_leitura(self):
        self.assertEqual(ler_aulas("# notas\n\n15; Git; revisão"), [(15, "Git; revisão")])

    def test_entrada_invalida(self):
        for texto in ["", "0; Git", "-1; Git", "dez; Git", "20;", "20"]:
            with self.subTest(texto=texto), self.assertRaises(ValueError):
                ler_aulas(texto)

    def test_limite_invalido(self):
        with self.assertRaises(ValueError):
            planejar([(10, "Git")], self.sexta, 0)

    def test_divisao_e_retomada(self):
        plano = planejar([(20, "A"), (50, "B"), (20, "C")], self.sexta, 45, True)
        self.assertEqual(list(plano), [self.sexta, self.segunda])
        self.assertEqual(plano[self.sexta][-1], ("B", 0, 25, 50))
        self.assertEqual(plano[self.segunda][0], ("B", 25, 50, 50))
        self.assertIn("**90 minutos**", markdown(plano))

    def test_inicio_no_sabado(self):
        sabado = date(2026, 12, 12)
        for pular, esperado in [(True, self.segunda), (False, sabado)]:
            self.assertEqual(list(planejar([(45, "A")], sabado, 45, pular)), [esperado])

    def test_conservacao_dos_minutos(self):
        for limite in range(1, 101):
            plano = planejar([(117, "A"), (28, "B")], self.sexta, limite)
            totais = [sum(f - i for _, i, f, _ in blocos) for blocos in plano.values()]
            self.assertEqual(sum(totais), 145)
            self.assertLessEqual(max(totais), limite)

    def test_preserva_arquivo_existente(self):
        with TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "aulas.txt"
            caminho.write_text("10; Git", encoding="utf-8")
            args = ["trilha.py", str(caminho), "--saida", str(caminho)]
            with patch("sys.argv", args), patch("sys.stderr"), self.assertRaises(SystemExit):
                main()
            self.assertEqual(caminho.read_text(encoding="utf-8"), "10; Git")


if __name__ == "__main__":
    unittest.main()
