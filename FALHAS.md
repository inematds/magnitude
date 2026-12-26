# Falhas corrigidas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 2026-12-26 | O leitor não avisava quando a placa tinha a mesma memória da linha, mas era outro modelo (RTX 5070 × RTX 3060) | Comparar só o nome "RTX NNNN" da linha com o da placa; teste novo | prompt |
| 2026-12-26 | Banner saiu com as palavras fora de ordem: o destaque estava no meio do título | Deixar a palavra de destaque no fim do título | prompt |
