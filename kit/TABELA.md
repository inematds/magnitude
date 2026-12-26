# TABELA: o que cada computador roda

**Medição dos criadores do Magnitude, não nossa.** Lida em 26/12/2026 em [magnitude.dev/benchmarks](https://magnitude.dev/benchmarks) (página v0.3.40, de 18/12/2026).
Os números são de **tokens por segundo na resposta** (tok/s). Token é um pedaço de palavra. Quanto maior o número, mais rápido a IA escreve.

| Máquina | Qwen4 35B-A3B | Mistral 5 Nano 95B | Qwen 3.8 Flash Next 180B | DeepSeek V4.1 Flash 552B |
|---|---:|---:|---:|---:|
| RTX 3060 12 GB + 32 GB de RAM | 77 | 38 | 28 | 6 |
| RTX 3090 24 GB + 64 GB de RAM | 277 | 97 | 79 | 15 |
| RTX 5090 32 GB + 64 GB de RAM | 710 | 270 | 179 | 31 |
| Mac mini M2 Pro 32 GB | 49 | 20 | 24 | 4 |
| Mac mini M4 Pro 48 GB | 96 | 41 | 53 | 6 |
| Mac mini M5 Pro 48 GB | 99 | 54 | 56 | 13 |
| DGX Spark 128 GB | 162 | 76 | 93 | 46 |

| | Qwen4 35B-A3B | Mistral 5 Nano 95B | Qwen 3.8 Flash Next 180B | DeepSeek V4.1 Flash 552B |
|---|---|---|---|---|
| Formato medido | NVFP4 (4 bits) | 2 bits | 2 bits | 2 bits |
| Tamanho na página de velocidade | 44 GB | 30 GB | 66 GB | 249 GB |
| Reserve no disco (o maior número publicado) | 44 GB | 33,1 GB | 70,1 GB | 258 GB |
| Versão do Magnitude medida | 0.3.20 | 0.3.40 | 0.3.20 | 0.3.20 |

## Como foi medido

- Pedido de programação com 4 mil tokens, uma conversa por vez, cache do pedido desligado.
- Decodificação especulativa **ligada**: um modelo pequeno adianta as próximas palavras e o grande confere. Isso acelera a resposta.
- SSD PCIe 4.0 nos PCs com RTX 3060 e 3090, PCIe 5.0 no da RTX 5090. SSD mais lento, número menor.
- Os tamanhos mudam entre as páginas oficiais (30 GB numa, 33,1 GB na outra). Por isso a linha "reserve no disco" usa o maior.

## Cuidado ao ler

- A sua conversa pode sair mais lenta: conversa longa, outros programas abertos e um SSD mais lento pesam.
- Máquina fora da tabela não tem número. O script `qual_maquina.py` avisa quando é o seu caso.
- O Magnitude muda quase todo dia (0.3.53 em 25/12/2026). Confira a página oficial antes de comprar peça por causa de um número.
