import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import copia_config as c  # noqa: E402


class Copia(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.d = Path(t.name)
        p = mock.patch.dict(os.environ, {v[0]: t.name for v in c.ARQUIVOS.values()})
        p.start()
        self.addCleanup(p.stop)

    def roda(self, *a):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            return c.main(list(a)), out.getvalue()

    def test_codex_volta_os_tres_arquivos(self):
        (self.d / "config.toml").write_text("antigo")
        (self.d / "magnitude.config.toml").write_text("velho")
        self.assertEqual(self.roda("guardar", "codex")[0], 0)
        (self.d / "config.toml").write_text("novo com chave-secreta")
        (self.d / "magnitude.models.json").write_text("{}")
        (self.d / "magnitude.config.toml").unlink()
        cod, out = self.roda("comparar", "codex")
        self.assertEqual(cod, 2)
        self.assertNotIn("chave-secreta", out)
        self.assertEqual(self.roda("voltar", "codex")[0], 0)
        self.assertEqual((self.d / "config.toml").read_text(), "antigo")
        self.assertEqual((self.d / "magnitude.config.toml").read_text(), "velho")
        self.assertFalse((self.d / "magnitude.models.json").exists())
        guardado = next(self.d.glob("depois-do-magnitude-*"))
        self.assertEqual((guardado / "config.toml").read_text(), "novo com chave-secreta")
        self.assertEqual(self.roda("comparar", "codex")[0], 0)

    def test_arquivo_que_nao_existia(self):
        self.assertEqual(self.roda("guardar", "claude-code")[0], 0)
        (self.d / "settings.json").write_text("{}")
        self.assertEqual(self.roda("voltar", "claude-code")[0], 0)
        self.assertFalse((self.d / "settings.json").exists())

    def test_nao_troca_copia_que_ja_existe(self):
        (self.d / "config.yaml").write_text("bom")
        self.roda("guardar", "hermes")
        (self.d / "config.yaml").write_text("mudado")
        self.assertEqual(self.roda("guardar", "hermes")[0], 1)
        self.assertEqual((self.d / "antes-do-magnitude/config.yaml").read_text(), "bom")

    def test_sem_copia_ou_copia_quebrada_nao_muda_nada(self):
        (self.d / "settings.json").write_text("atual")
        self.assertEqual(self.roda("voltar", "claude-code")[0], 1)
        self.roda("guardar", "claude-code")
        (self.d / "antes-do-magnitude/settings.json").unlink()
        self.assertEqual(self.roda("voltar", "claude-code")[0], 1)
        self.assertEqual((self.d / "settings.json").read_text(), "atual")

    def test_uso_errado(self):
        for a in ([], ["guardar"], ["guardar", "outra"], ["apagar", "codex"]):
            self.assertEqual(self.roda(*a)[0], 1)


if __name__ == "__main__":
    unittest.main()
