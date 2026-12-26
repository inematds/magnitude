# Falhas corrigidas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-26 | O leitor dava números da RTX 3060 para uma GTX antiga de 12 GB | Placa anterior à RTX 30 sai sem número, com o motivo; 5 placas nos testes | prompt |
| 2026-12-26 | A cópia antes de conectar cobria um dos três arquivos do Codex, não previa arquivo inexistente, e a volta só mostrava o Claude Code | `copia_config.py` com guardar, comparar e voltar, e testes | prompt |
| 2026-12-26 | As listas mandavam desinstalar antes de apagar os modelos | Ordem numerada: desconectar, apagar modelos, desinstalar | prompt |
| 2026-12-26 | O leitor não avisava quando a placa tinha a mesma memória da linha, mas era outro modelo (RTX 5070 × RTX 3060) | Comparar só o nome "RTX NNNN" da linha com o da placa; teste novo | prompt |
| 2026-12-26 | Banner saiu com as palavras fora de ordem: o destaque estava no meio do título | Deixar a palavra de destaque no fim do título | prompt |
