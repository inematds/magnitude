#!/usr/bin/env python3
"""qual_maquina.py — lê o seu computador e mostra a máquina mais próxima na tabela dos criadores do Magnitude.

Só leitura: não usa a rede, não instala, não baixa e não grava nada. Python 3.8 ou mais novo, sem dependências.

  python3 kit/qual_maquina.py                          lê este computador
  python3 kit/qual_maquina.py --vram 12 --ram 32       simula outro computador (valores em GB)
  python3 kit/qual_maquina.py --tipo mac --ram 48 --chip "M4 Pro"
  python3 kit/qual_maquina.py --pasta D:\\modelos       mede o disco livre em outra pasta

Saída: 0 = achou máquina parecida · 2 = não há máquina parecida na tabela · 1 = valor inválido ou RAM ilegível
"""
import argparse
import ctypes
import json
import math
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

DADOS = Path(__file__).resolve().parent / "maquinas.json"
GB = 1024 ** 3
PERTO = 0.9        # um PC "de 32 GB" costuma mostrar 30 ou 31
ANTIGA = re.compile(r"\b(GTX|GT \d|MX\d|TITAN|Quadro|RTX 20\d\d|Tesla|T4\b)", re.I)  # antes da geração RTX 30
MUITO_MAIOR = 1.35  # acima disso a linha vira piso, não comparação


def roda(*cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
        return r.stdout.strip() if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def le_ram():
    sistema = platform.system()
    if sistema == "Linux":
        m = re.search(r"^MemTotal:\s+(\d+) kB", Path("/proc/meminfo").read_text(), re.M)
        return int(m.group(1)) * 1024 / GB if m else None
    if sistema == "Darwin":
        v = roda("sysctl", "-n", "hw.memsize")
        return int(v) / GB if v.isdigit() else None
    if sistema == "Windows":
        class Memoria(ctypes.Structure):
            _fields_ = [("tamanho", ctypes.c_ulong), ("carga", ctypes.c_ulong)] + [
                (n, ctypes.c_ulonglong) for n in ("total", "livre", "pag_t", "pag_l", "virt_t", "virt_l", "ext")]
        m = Memoria()
        m.tamanho = ctypes.sizeof(m)
        return m.total / GB if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)) else None
    return None


def separa_placas(saida):
    """Texto do nvidia-smi -> [(nome, GB ou None)]. Memória compartilhada aparece como [N/A]."""
    placas = []
    for linha in saida.splitlines():
        nome, _, mem = linha.rpartition(",")
        if nome.strip():
            mem = mem.strip()
            placas.append((nome.strip(), float(mem) / 1024 if re.fullmatch(r"\d+(\.\d+)?", mem) else None))
    return placas


def le_placas():
    return separa_placas(roda("nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"))


def le_maquina():
    """tipo: placa | mac | spark | sem-placa. vram = a maior placa, nunca a soma."""
    m = {"tipo": "sem-placa", "vram": 0.0, "ram": le_ram(), "chip": "", "placas": 0}
    if platform.system() == "Darwin":
        m["chip"] = roda("sysctl", "-n", "machdep.cpu.brand_string")
        if "Apple" in m["chip"] or platform.machine() == "arm64":
            m["tipo"] = "mac"
        return m
    placas = le_placas()
    if any("GB10" in nome for nome, _ in placas):
        m.update(tipo="spark", chip="GB10")
        return m
    com_memoria = [(gb, nome) for nome, gb in placas if gb]
    if com_memoria:
        gb, nome = max(com_memoria)
        m.update(tipo="placa", vram=gb, chip=nome, placas=len(com_memoria))
    return m


def compara(m, maquinas):
    """(linha, parecida, motivo). Nunca devolve linha maior que a máquina da pessoa: a tabela não vira promessa."""
    if m["tipo"] == "placa" and ANTIGA.search(m["chip"]):
        return None, False, "a documentação pede NVIDIA RTX 30 ou mais nova para usar a placa por CUDA, e a sua parece anterior"
    do_tipo = [x for x in maquinas if x["tipo"] == m["tipo"]]
    if not do_tipo:
        return None, False, "a tabela só tem PC com placa NVIDIA, Mac com chip Apple e DGX Spark"
    cabem = [x for x in do_tipo if m["ram"] >= x["ram"] * PERTO and m["vram"] >= x["vram"] * PERTO]
    if not cabem:
        menor = min(do_tipo, key=lambda x: (x["vram"], x["ram"]))
        return None, False, f"o seu fica abaixo da menor da tabela ({menor['nome']})"
    topo = max((x["vram"], x["ram"]) for x in cabem)
    empate = [x for x in cabem if (x["vram"], x["ram"]) == topo]
    linha = next((x for x in empate if m["chip"] and mesmo_chip(x["nome"], m["chip"])), empate[0])
    folga = max(m["vram"] / linha["vram"] if linha["vram"] else 1, m["ram"] / linha["ram"])
    if folga > MUITO_MAIOR:
        return linha, False, "o seu tem bem mais memória que esta linha; use os números como piso, não como previsão"
    return linha, True, ""


def mesmo_chip(nome, chip):
    a = re.search(r"\bM\d+( Pro| Max| Ultra)?\b", nome)
    b = re.search(r"\bM\d+( Pro| Max| Ultra)?\b", chip)
    return bool(a and b and a.group(0) == b.group(0))


def avisos(m, linha):
    a = []
    chip = m["chip"]
    if m["tipo"] == "placa":
        medida = re.match(r"RTX \d+", linha["nome"]).group(0) if linha else ""
        if linha and chip and not re.search(medida + r"\b(?! Ti| Laptop)", chip):
            a.append("A sua placa não é a mesma desta linha. Memória igual não garante velocidade igual.")
        if m["placas"] > 1:
            a.append("Você tem mais de uma placa: usei só a maior, sem somar.")
    if m["tipo"] == "mac" and linha and not mesmo_chip(linha["nome"], chip):
        a.append("O chip do seu Mac não é o desta linha. Memória igual não garante velocidade igual.")
    if m["tipo"] == "sem-placa":
        a.append("Não achei placa NVIDIA nem chip Apple. Placa AMD ou Intel funciona no Magnitude, mas os criadores "
                 "não publicaram números dela nesta tabela.")
    return a


def disco_por_modelo(livre, modelos):
    out = []
    for x in modelos:
        falta = x["disco_gb"] * 1.1 - livre
        out.append((x, falta <= 0, max(0, math.ceil(falta))))
    return out


def n(v):
    return f"{v:.1f}".rstrip("0").rstrip(".").replace(".", ",")


def positivo(t):
    try:
        v = float(t.replace(",", "."))
    except ValueError:
        v = math.nan
    if not math.isfinite(v) or v < 0:
        raise argparse.ArgumentTypeError(f"'{t}' não serve: use um número em GB, zero ou maior")
    return v


class Leitor(argparse.ArgumentParser):
    def error(self, msg):
        print(f"Valor inválido: {msg}", file=sys.stderr)
        raise SystemExit(1)


def main(argv=None):
    p = Leitor(description="Mostra a máquina mais próxima da sua na tabela dos criadores do Magnitude. Só leitura.")
    p.add_argument("--ram", type=positivo, help="RAM em GB (simula)")
    p.add_argument("--vram", type=positivo, help="memória da placa de vídeo em GB (simula)")
    p.add_argument("--disco", type=positivo, help="disco livre em GB (simula)")
    p.add_argument("--tipo", choices=["placa", "mac", "spark", "sem-placa"], help="tipo da máquina (simula)")
    p.add_argument("--chip", help='nome do chip ou da placa (simula), ex.: "M4 Pro"')
    p.add_argument("--pasta", default=str(Path.home()), help="onde medir o disco livre (padrão: a sua pasta de usuário)")
    a = p.parse_args(argv)
    if a.ram == 0:
        p.error("--ram precisa ser maior que zero")
    if a.vram and a.tipo in ("mac", "spark", "sem-placa"):
        p.error(f"--vram não combina com --tipo {a.tipo}")
    if a.tipo == "placa" and not a.vram:
        p.error("--tipo placa precisa de --vram maior que zero")

    dados = json.loads(DADOS.read_text(encoding="utf-8"))
    simulada = any(v is not None for v in (a.ram, a.vram, a.tipo, a.chip))
    if simulada:
        if a.ram is None:
            p.error("para simular outro computador, informe também --ram")
        tipo = a.tipo or ("placa" if a.vram else "sem-placa")
        m = {"tipo": tipo, "vram": a.vram or 0.0, "ram": a.ram, "chip": a.chip or "", "placas": 1 if a.vram else 0}
    else:
        m = le_maquina()
        if not m["ram"]:
            print("Não consegui ler a RAM. Veja o valor nas configurações do sistema e use --ram.", file=sys.stderr)
            return 1
    if a.disco is not None:
        disco = a.disco
    else:
        try:
            disco = shutil.disk_usage(a.pasta).free / GB
        except OSError:
            p.error(f"não achei a pasta {a.pasta}")

    print("Seu computador" + (" (simulado)" if simulada else ""))
    print(f"  RAM: {n(m['ram'])} GB" + (" (a placa usa a mesma memória)" if m["tipo"] in ("mac", "spark") else ""))
    if m["vram"]:
        print(f"  Placa de vídeo: {n(m['vram'])} GB" + (f" ({m['chip']})" if m["chip"] else ""))
    elif m["chip"]:
        print(f"  Chip: {m['chip']}")
    print(f"  Disco livre: {n(disco)} GB\n")

    linha, parecida, motivo = compara(m, dados["maquinas"])
    if parecida:
        print(f"Máquina mais próxima: {linha['nome']}")
    else:
        print(f"Não há máquina parecida na tabela: {motivo}.")
        if linha:
            print(f"Linha logo abaixo da sua: {linha['nome']}")
    for x in avisos(m, linha):
        print(f"  Atenção: {x}")
    print()
    cab = f"{'Modelo':<27}{'Download':>10}{'Velocidade':>13}   Disco"
    print(cab)
    for i, (x, cabe, falta) in enumerate(disco_por_modelo(disco, dados["modelos"])):
        vel = f"{linha['tok_s'][i]} tok/s" if linha else "sem número"
        print(f"{x['nome']:<27}{n(x['disco_gb']) + ' GB':>10}{vel:>13}   " + ("cabe" if cabe else f"faltam {falta} GB"))
    print(f"\nVelocidade: {dados['aviso']} ({dados['fonte']}, lida em 26/12/2026).")
    print("O próprio Magnitude mede o seu computador e recomenda modelos antes do download.")
    print("Nada foi instalado, baixado nem mudado.")
    return 0 if parecida else 2


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    sys.exit(main())
