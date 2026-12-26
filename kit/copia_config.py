#!/usr/bin/env python3
"""copia_config.py — guarda a configuração da sua ferramenta antes de ligar o Magnitude, compara e traz de volta.

  python3 kit/copia_config.py guardar  claude-code     (ou codex, ou hermes)
  python3 kit/copia_config.py comparar claude-code     só lê: diz o que mudou, sem mostrar o conteúdo
  python3 kit/copia_config.py voltar   claude-code     traz de volta; o que estava no lugar é guardado, nunca apagado

A cópia fica na pasta "antes-do-magnitude", ao lado da configuração. Ela pode ter chaves: não envie a ninguém.
Respeita CLAUDE_CONFIG_DIR, CODEX_HOME e HERMES_HOME. Não usa a rede. Saída: 0 = certo · 1 = parou · 2 = há diferença
"""
import json
import os
import platform
import shutil
import sys
from datetime import datetime
from pathlib import Path

ARQUIVOS = {
    "claude-code": ("CLAUDE_CONFIG_DIR", ".claude", ["settings.json"]),
    "codex": ("CODEX_HOME", ".codex", ["config.toml", "magnitude.models.json", "magnitude.config.toml"]),
    "hermes": ("HERMES_HOME", ".hermes", ["config.yaml"]),
}


def pasta(ferramenta):
    var, padrao, _ = ARQUIVOS[ferramenta]
    if os.environ.get(var):
        return Path(os.environ[var]).expanduser()
    if ferramenta == "hermes" and platform.system() == "Windows" and os.environ.get("LOCALAPPDATA"):
        return Path(os.environ["LOCALAPPDATA"]) / "hermes"
    return Path.home() / padrao


def guardar(base, nomes):
    copia = base / "antes-do-magnitude"
    if copia.exists():
        print(f"Já existe uma cópia em {copia}. Não mexi nela.\n"
              "Se ela é antiga, mude o nome da pasta e rode de novo, com a ferramenta desconectada do Magnitude.")
        return 1
    if not base.is_dir():
        print(f"Não achei a pasta {base}. Abra a ferramenta uma vez e rode de novo.")
        return 1
    copia.mkdir(mode=0o700)
    existia = {}
    for n in nomes:
        existia[n] = (base / n).is_file()
        if existia[n]:
            shutil.copy2(base / n, copia / n)
        print(f"  {n}: " + ("copiado" if existia[n] else "não existia (anotado)"))
    (copia / "lista.json").write_text(json.dumps(existia, indent=1), encoding="utf-8")
    print(f"Cópia guardada em {copia}")
    return 0


def situacao(base, copia, existia):
    for n, tinha in existia.items():
        agora = base / n
        if tinha:
            igual = agora.is_file() and agora.read_bytes() == (copia / n).read_bytes()
            yield n, tinha, igual, "igual à cópia" if igual else ("mudou" if agora.is_file() else "sumiu")
        else:
            yield n, tinha, not agora.exists(), "não existia antes" if agora.exists() else "não existe, como antes"


def comparar(base, copia, existia):
    muda = False
    for n, _, igual, texto in situacao(base, copia, existia):
        print(f"  {n}: {texto}")
        muda |= not igual
    print("Há diferença." if muda else "Tudo como antes.")
    return 2 if muda else 0


def voltar(base, copia, existia):
    guarda = base / f"depois-do-magnitude-{datetime.now():%Y%m%d-%H%M%S}"
    for n, tinha, igual, _ in list(situacao(base, copia, existia)):
        if igual:
            print(f"  {n}: já estava como antes")
            continue
        if (base / n).exists():
            guarda.mkdir(mode=0o700, exist_ok=True)
            shutil.move(str(base / n), str(guarda / n))
        if tinha:
            shutil.copy2(copia / n, base / n)
        print(f"  {n}: " + ("voltou ao que era" if tinha else "saiu do lugar, porque não existia antes"))
    if guarda.exists():
        print(f"O que estava no lugar foi para {guarda}")
    print("Pronto. Feche e abra a ferramenta.")
    return 0


def main(argv):
    if len(argv) != 2 or argv[0] not in ("guardar", "comparar", "voltar") or argv[1] not in ARQUIVOS:
        print(__doc__, file=sys.stderr)
        return 1
    acao, ferramenta = argv
    base, nomes = pasta(ferramenta), ARQUIVOS[ferramenta][2]
    if acao == "guardar":
        return guardar(base, nomes)
    copia = base / "antes-do-magnitude"
    try:
        existia = json.loads((copia / "lista.json").read_text(encoding="utf-8"))
        falta = [n for n, tinha in existia.items() if tinha and not (copia / n).is_file()]
    except (OSError, ValueError):
        print(f"Não achei uma cópia completa em {copia}. Nada foi mudado.")
        return 1
    if falta:
        print(f"A cópia está sem {', '.join(falta)}. Nada foi mudado.")
        return 1
    return comparar(base, copia, existia) if acao == "comparar" else voltar(base, copia, existia)


if __name__ == "__main__":
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
