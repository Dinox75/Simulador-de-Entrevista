import io
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from entrevista import PERGUNTAS, simular


class EntrevistaTest(unittest.TestCase):
    def test_resumo_identifica_temas_pulados_sem_repetir_resposta(self):
        respostas = iter(["projeto fictício", "", "exemplo", " ", "objetivo"])
        saida = []
        simular(lambda _: next(respostas), saida.append)
        texto = "\n".join(saida)
        self.assertIn("3/5 perguntas praticadas", texto)
        self.assertIn("Experiência, Desenvolvimento", texto)
        self.assertNotIn("projeto fictício", texto)

    def test_importacao_nao_abre_entrevista(self):
        resultado = subprocess.run(
            [sys.executable, "-c", "import entrevista"],
            capture_output=True, text=True, timeout=10, check=True,
        )
        self.assertEqual(resultado.stdout, "")

    def test_entrada_real_e_encerramento_sem_erro(self):
        arquivo = Path(__file__).resolve().parents[1] / "entrevista.py"
        resultado = subprocess.run(
            [sys.executable, str(arquivo)],
            input="Exemplo fictício\n" * len(PERGUNTAS),
            capture_output=True, text=True, timeout=10, check=True,
        )
        self.assertIn("5/5 perguntas praticadas", resultado.stdout)
        self.assertNotIn("CPF", resultado.stdout)
        self.assertNotIn("Exemplo fictício", resultado.stdout)

    def test_interrupcao_limpa(self):
        def interromper(_):
            raise KeyboardInterrupt

        saida = io.StringIO()
        with redirect_stdout(saida):
            self.assertEqual(simular(interromper), 0)
        self.assertIn("Treino encerrado", saida.getvalue())


if __name__ == "__main__":
    unittest.main()
