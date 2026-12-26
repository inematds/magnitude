"""Rodar da raiz do repo: python3 -m unittest discover -s kit/testes -v"""
import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT))
import qual_maquina as q  # noqa: E402

DADOS = json.loads((KIT / "maquinas.json").read_text(encoding="utf-8"))


def roda(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            cod = q.main(list(args))
        except SystemExit as e:
            cod = e.code
    return cod, out.getvalue(), err.getvalue()


class Escolha(unittest.TestCase):
    def acha(self, esperado, *args):
        cod, out, _ = roda(*args, "--disco", "500")
        self.assertEqual(cod, 0, out)
        self.assertIn("Máquina mais próxima: " + esperado, out)
        return out

    def test_cada_linha_da_tabela_acha_ela_mesma(self):
        for x in DADOS["maquinas"]:
            args = ["--ram", str(x["ram"]), "--tipo", x["tipo"], "--chip", x["nome"]]
            if x["vram"]:
                args += ["--vram", str(x["vram"])]
            out = self.acha(x["nome"], *args)
            for v in x["tok_s"]:
                self.assertIn(f"{v} tok/s", out)

    def test_leitura_um_pouco_menor_que_o_nominal(self):
        self.acha("RTX 3060 12 GB", "--vram", "11,6", "--ram", "31,2")

    def test_placa_grande_com_pouca_ram_desce_de_linha(self):
        cod, out, _ = roda("--vram", "24", "--ram", "32", "--disco", "500")
        self.assertEqual(cod, 2)
        self.assertIn("RTX 3060", out)
        self.assertNotIn("277", out)

    def test_abaixo_da_menor_linha(self):
        for args in (["--vram", "8", "--ram", "32"], ["--vram", "12", "--ram", "16"], ["--tipo", "mac", "--ram", "16"]):
            cod, out, _ = roda(*args, "--disco", "500")
            self.assertEqual(cod, 2)
            self.assertIn("Não há máquina parecida", out)
            self.assertNotRegex(out, r"\d+ tok/s")

    def test_bem_maior_que_a_linha_vira_piso(self):
        cod, out, _ = roda("--vram", "32", "--ram", "256", "--disco", "500")
        self.assertEqual(cod, 2)
        self.assertIn("piso", out)

    def test_sem_placa(self):
        cod, out, _ = roda("--ram", "64", "--disco", "500")
        self.assertEqual(cod, 2)
        self.assertIn("AMD ou Intel", out)

    def test_mac_nao_compara_com_spark(self):
        cod, out, _ = roda("--tipo", "mac", "--ram", "128", "--chip", "M4 Max", "--disco", "500")
        self.assertEqual(cod, 2)
        self.assertNotIn("DGX", out)

    def test_chip_e_placa_diferentes_avisam(self):
        self.assertIn("chip do seu Mac", self.acha("Mac mini M4 Pro", "--tipo", "mac", "--ram", "48", "--chip", "M3 Max"))
        self.assertIn("não é a mesma", self.acha("RTX 3060", "--vram", "12", "--ram", "32", "--chip", "NVIDIA GeForce RTX 5070"))
        self.assertNotIn("Atenção", self.acha("RTX 3060", "--vram", "12", "--ram", "32", "--chip", "NVIDIA GeForce RTX 3060"))

    def test_nvidia_antiga_sai_sem_numero(self):
        for chip in ("NVIDIA GeForce GTX TITAN X", "NVIDIA TITAN Xp", "NVIDIA GeForce RTX 2060", "Quadro RTX 6000", "Tesla P40"):
            cod, out, _ = roda("--vram", "12", "--ram", "32", "--disco", "500", "--chip", chip)
            self.assertEqual(cod, 2, chip)
            self.assertIn("RTX 30 ou mais nova", out)
            self.assertNotRegex(out, r"\d+ tok/s")
        self.acha("RTX 3060", "--vram", "12", "--ram", "32", "--chip", "NVIDIA RTX 4000 Ada")



class Disco(unittest.TestCase):
    def test_disco_curto(self):
        _, out, _ = roda("--vram", "12", "--ram", "32", "--disco", "60")
        self.assertRegex(out, r"Mistral 5 Nano 95B.*cabe")
        self.assertRegex(out, r"DeepSeek.*faltam 224 GB")


class Invalida(unittest.TestCase):
    def test_valores_invalidos(self):
        for args in (["--ram", "abc"], ["--ram", "-1"], ["--ram", "0"], ["--ram", "nan"], ["--ram", "inf"], ["--ram", ""],
                     ["--vram", "12"], ["--ram", "32", "--tipo", "placa"], ["--ram", "32", "--tipo", "torradeira"],
                     ["--ram", "32", "--tipo", "mac", "--vram", "8"], ["--pasta", "/nao/existe/mesmo"]):
            cod, out, err = roda(*args)
            self.assertEqual(cod, 1, args)
            self.assertIn("Valor inválido", err)
            self.assertNotIn("Máquina mais próxima", out)

    def test_ram_ilegivel(self):
        with mock.patch.object(q, "le_ram", return_value=None), mock.patch.object(q, "le_placas", return_value=[]):
            cod, _, err = roda("--disco", "10")
        self.assertEqual(cod, 1)
        self.assertIn("Não consegui ler a RAM", err)


class Leitura(unittest.TestCase):
    def test_nvidia_smi(self):
        self.assertEqual(q.separa_placas("NVIDIA GeForce RTX 3060, 12288\n"), [("NVIDIA GeForce RTX 3060", 12.0)])
        self.assertEqual(q.separa_placas("NVIDIA GB10, [N/A]"), [("NVIDIA GB10", None)])
        self.assertEqual(q.separa_placas(""), [])

    def test_duas_placas_nao_somam(self):
        with mock.patch.object(q.platform, "system", return_value="Linux"), mock.patch.object(q, "le_ram", return_value=64.0), \
                mock.patch.object(q, "le_placas", return_value=[("RTX 3060", 12.0), ("RTX 3060", 12.0)]):
            m = q.le_maquina()
        self.assertEqual((m["vram"], m["placas"]), (12.0, 2))

    def test_sem_rede_e_sem_escrita(self):
        fonte = (KIT / "qual_maquina.py").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"\b(urllib|socket|requests|http\.client|write_text|unlink|rmtree)\b|open\(", fonte))


class Tabela(unittest.TestCase):
    def test_tabela_md_igual_aos_dados(self):
        md = (KIT / "TABELA.md").read_text(encoding="utf-8")
        for x in DADOS["maquinas"]:
            self.assertIn(f"| {x['nome']} | " + " | ".join(map(str, x["tok_s"])) + " |", md)


if __name__ == "__main__":
    unittest.main()
