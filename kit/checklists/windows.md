# Lista para Windows

Da documentação oficial, lida em 26/12/2026. **Nós não fizemos esta instalação.** Se a tela estiver diferente, vale a [página oficial](https://docs.magnitude.dev/installation/windows).

## Antes de baixar

- [ ] Windows 10 versão 1809 ou mais novo, ou Windows 11, de 64 bits.
- [ ] Placa NVIDIA: é RTX 30 ou mais nova e o driver está instalado. AMD e Intel: driver atualizado, com Vulkan 1.3 ou mais novo.
- [ ] Em **Gerenciador de Tarefas → Desempenho**, vi a RAM e a memória dedicada da placa. As duas não se somam.
- [ ] Rodei `python3 kit/qual_maquina.py` (no Windows, `py kit\qual_maquina.py`) e vi a linha mais próxima da tabela.
- [ ] Tenho espaço no disco para o programa e para o modelo, com folga.

## Instalar

- [ ] Baixei o instalador em [magnitude.dev/download](https://magnitude.dev/download?os=windows#downloads).
- [ ] Rodei o `.exe` até o fim.
- [ ] Abri o Magnitude. Para usar o comando `magnitude`, abra um terminal novo.

## Primeiro uso

- [ ] Vi em **Settings → General → Your machine** se o Magnitude achou a minha placa.
- [ ] Escolhi um dos modelos recomendados e cliquei em **Download**.
- [ ] Fiz uma pergunta simples em **Chat**.
- [ ] Vi a velocidade real em **Settings → Usage** e comparei com a estimativa.
- [ ] Só depois disso, liguei a minha ferramenta, com a cópia feita antes: [CONECTAR.md](../CONECTAR.md).

## Se quiser tirar

- [ ] 1º: **Connections → Disconnect** em cada ferramenta ligada. Depois, confira cada uma: `py kit\copia_config.py comparar claude-code` (ou `codex`, ou `hermes`). Ficou diferente? Veja [como voltar](../CONECTAR.md#4-como-voltar).
- [ ] 2º: apague os modelos no aplicativo, em **Models → ⋯ → Delete**. Sem isso, eles continuam em `%USERPROFILE%\.magnitude` e ocupam dezenas de gigabytes.
- [ ] 3º: Em **Configurações → Aplicativos**, desinstale o Magnitude.
