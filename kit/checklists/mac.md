# Lista para Mac

Da documentação oficial, lida em 26/12/2026. **Nós não fizemos esta instalação.** Se a tela estiver diferente, vale a [página oficial](https://docs.magnitude.dev/installation/macos).

## Antes de baixar

- [ ] macOS 15 (Sequoia) ou mais novo.
- [ ] Em **menu Apple → Sobre Este Mac**, vi o chip. Apple (M1, M2…) usa a placa do próprio chip. Intel usa só o processador e fica bem mais lento.
- [ ] Sei quanta memória tenho. Ela é dividida com o macOS e os outros programas.
- [ ] Rodei `python3 kit/qual_maquina.py` (no Windows, `py kit\qual_maquina.py`) e vi a linha mais próxima da tabela.
- [ ] Tenho espaço no disco para o programa e para o modelo, com folga.

## Instalar

- [ ] Baixei em [magnitude.dev/download](https://magnitude.dev/download?os=macos#downloads) a versão do meu chip: Apple Silicon ou Intel.
- [ ] Abri o `.dmg` e arrastei o Magnitude para Aplicativos.
- [ ] Abri o Magnitude. Abrir uma vez também registra o comando `magnitude`; use um terminal novo.

## Primeiro uso

- [ ] Vi em **Settings → General → Your machine** se o Magnitude achou a minha placa.
- [ ] Escolhi um dos modelos recomendados e cliquei em **Download**.
- [ ] Fiz uma pergunta simples em **Chat**.
- [ ] Vi a velocidade real em **Settings → Usage** e comparei com a estimativa.
- [ ] Só depois disso, liguei a minha ferramenta, com a cópia feita antes: [CONECTAR.md](../CONECTAR.md).

## Se quiser tirar

- [ ] 1º: **Connections → Disconnect** em cada ferramenta ligada. Depois, confira cada uma: `python3 kit/copia_config.py comparar claude-code` (ou `codex`, ou `hermes`). Ficou diferente? Veja [como voltar](../CONECTAR.md#4-como-voltar).
- [ ] 2º: apague os modelos no aplicativo, em **Models → ⋯ → Delete**. Sem isso, eles continuam em `~/.magnitude` e ocupam dezenas de gigabytes.
- [ ] 3º: Feche o Magnitude e mova-o de Aplicativos para o Lixo.
