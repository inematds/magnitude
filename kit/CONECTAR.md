# CONECTAR: Claude Code, Codex e Hermes

Resumo da documentação oficial, lida em 26/12/2026. **Nós não instalamos nem rodamos o Magnitude.**
No aplicativo: **Connections → a sua ferramenta → Connect**. Escolha um modelo já baixado no cartão, clique no comando para copiar e cole no terminal, na pasta do projeto. No Windows, use o PowerShell.

## O que muda no seu computador

| Ferramenta | Arquivo que o Connect grava | Depois de conectar |
|---|---|---|
| Claude Code | `~/.claude/settings.json` | Tudo passa pelo Magnitude, inclusive os modelos da sua conta. Com login, eles continuam indo para o provedor. Sem login, o Magnitude põe uma credencial provisória e responde com o modelo local. |
| Codex | `~/.codex/config.toml` e `~/.codex/magnitude.models.json` (e apaga o antigo `~/.codex/magnitude.config.toml`) | Tudo passa pelo Magnitude, inclusive os modelos da sua conta. |
| Hermes | `~/.hermes/config.yaml` (no Windows, `%LOCALAPPDATA%\hermes\config.yaml`) | Ganha um provedor chamado `magnitude`. |

**No Claude Code e no Codex, o Magnitude precisa ficar aberto**, mesmo quando você usa um modelo da sua conta. Se ele fechar, a ferramenta fica sem resposta até você reabrir ou desconectar.

## 1. Faça a cópia antes

A documentação não fala em cópia automática. Copie você mesmo, com a ferramenta fechada. Se o arquivo não existir, não há o que copiar: anote isso.

Mac e Linux (rode só a linha da sua ferramenta):

```sh
cp ~/.claude/settings.json ~/.claude/settings.json.antes-do-magnitude
cp ~/.codex/config.toml ~/.codex/config.toml.antes-do-magnitude
cp ~/.hermes/config.yaml ~/.hermes/config.yaml.antes-do-magnitude
```

Windows (PowerShell):

```powershell
Copy-Item "$HOME\.claude\settings.json" "$HOME\.claude\settings.json.antes-do-magnitude"
Copy-Item "$HOME\.codex\config.toml" "$HOME\.codex\config.toml.antes-do-magnitude"
Copy-Item "$env:LOCALAPPDATA\hermes\config.yaml" "$env:LOCALAPPDATA\hermes\config.yaml.antes-do-magnitude"
```

Esses arquivos podem guardar chaves. Não envie a cópia para ninguém nem para um repositório.

## 2. Conecte

Pelo aplicativo ou pelo terminal:

```sh
magnitude connections connect claude-code
magnitude connections connect codex
magnitude connections connect hermes
```

## 3. Abra a ferramenta com o modelo local

Troque `MODEL_ID` pelo código exato do modelo. O comando que você copia no aplicativo já vem com ele.

```sh
claude --model anthropic-local/MODEL_ID
codex -c model_provider=magnitude --model magnitude-local/MODEL_ID
hermes --provider custom:magnitude --model MODEL_ID
```

## 4. Como voltar

1. No Magnitude, abra **Connections** e clique em **Disconnect**.
2. Feche e abra a ferramenta de novo.
3. Compare o arquivo com a sua cópia. Se algo ficou diferente, traga a cópia de volta. Exemplo com o Claude Code:

```sh
diff ~/.claude/settings.json ~/.claude/settings.json.antes-do-magnitude
cp ~/.claude/settings.json.antes-do-magnitude ~/.claude/settings.json
```

Mudou outra configuração depois da cópia? Então corrija à mão, para não perder a mudança.

## Se der errado

- **A ferramenta não vê o modelo:** confira se o download terminou, use **Refresh connection** e reabra a ferramenta.
- **O Claude Code parou de responder:** o Magnitude está aberto? Sem login no Claude Code, também é preciso ter um modelo carregado.
- **Entrou na conta do Claude Code depois de conectar:** conecte de novo, para ele usar o seu login.
- **Outro computador da casa:** só com **Settings → Network → Network access** ligado e com a chave. De outro aparelho, só os modelos locais respondem. Não abra essa porta para a internet.

Fontes: [Claude Code](https://docs.magnitude.dev/integrations/claude-code) · [Codex](https://docs.magnitude.dev/integrations/codex) · [Hermes](https://docs.magnitude.dev/integrations/hermes) · [Problemas](https://docs.magnitude.dev/troubleshooting)
