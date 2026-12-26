# Lista para Linux

Da documentação oficial, lida em 26/12/2026. **Nós não fizemos esta instalação.** Se a tela estiver diferente, vale a [página oficial](https://docs.magnitude.dev/installation/linux).

## Antes de baixar

- [ ] glibc 2.34 ou mais nova: Ubuntu 22.04, Debian 12 e RHEL 9 servem. Veja com `ldd --version`. Alpine não serve.
- [ ] Placa NVIDIA: é RTX 30 ou mais nova e `nvidia-smi` mostra a placa. AMD e Intel: driver com Vulkan 1.3 ou mais novo (na AMD, o Mesa). O Magnitude não usa ROCm.
- [ ] Sei o meu processador: `uname -m` mostra `x86_64` (x64) ou `aarch64` (ARM64).
- [ ] Rodei `python3 kit/qual_maquina.py` (no Windows, `py kit\qual_maquina.py`) e vi a linha mais próxima da tabela.
- [ ] Tenho espaço no disco para o programa e para o modelo, com folga.

## Instalar

- [ ] Baixei o pacote em [magnitude.dev/download](https://magnitude.dev/download?os=linux#downloads): `.deb` (Ubuntu, Debian), `.rpm` (Fedora, Red Hat) ou `.pkg.tar.zst` (Arch, só x64).
- [ ] Instalei pela loja do sistema ou pelo terminal. No Ubuntu: `sudo apt install ./magnitude-desktop.deb` (troque pelo nome do seu arquivo).
- [ ] Abri o Magnitude pelo menu de aplicativos.

## Primeiro uso

- [ ] Vi em **Settings → General → Your machine** se o Magnitude achou a minha placa.
- [ ] Escolhi um dos modelos recomendados e cliquei em **Download**.
- [ ] Fiz uma pergunta simples em **Chat**.
- [ ] Vi a velocidade real em **Settings → Usage** e comparei com a estimativa.
- [ ] Só depois disso, liguei a minha ferramenta, com a cópia feita antes: [CONECTAR.md](../CONECTAR.md).

## Se quiser tirar

- [ ] 1º: **Connections → Disconnect** em cada ferramenta ligada. Depois, confira cada uma: `python3 kit/copia_config.py comparar claude-code` (ou `codex`, ou `hermes`). Ficou diferente? Veja [como voltar](../CONECTAR.md#4-como-voltar).
- [ ] 2º: apague os modelos no aplicativo, em **Models → ⋯ → Delete**. Sem isso, eles continuam em `~/.magnitude` e ocupam dezenas de gigabytes.
- [ ] 3º: Remova o Magnitude pelo gerenciador de programas do sistema.
