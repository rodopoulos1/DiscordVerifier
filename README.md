🌐 **Idioma / Language:** [Português](README.md) · [English](README.en.md)

📖 **Primeira vez aqui?** Veja o [Tutorial completo para iniciantes](TUTORIAL.md)

❓ **Algo deu errado?** Consulte o [FAQ e solução de problemas](FAQ.md)

---

# 🔐 Discord Verifier

Bot Discord de verificação de membros. Ao entrar no servidor, o usuário precisa clicar num botão e resolver um captcha visual para receber o cargo de membro verificado.

Toda a configuração é feita pelo arquivo `.env` — sem nenhum comando de setup no Discord.

---

## ✨ Funcionalidades

- 🔄 Embed de verificação enviada automaticamente no canal configurado (persistente entre restarts)
- 🧩 Captcha visual com 6 caracteres gerado por imagem
- 📅 Verificação de idade mínima da conta Discord
- 🎭 Cargo inicial dado ao entrar, removido após verificar (opcional)
- 📋 Log de cada verificação em canal dedicado (opcional)
- 🛡️ Comando `/autorizar` para verificar membros manualmente (admin)
- 💾 Registro de todos os verificados em banco SQLite local

---

## 🚀 Instalação

```bash
git clone https://github.com/rodopoulos1/DiscordVerifier.git
cd DiscordVerifier
pip install -r requirements.txt
cp .env.example .env
```

Edite o `.env` com as suas configurações e rode:

```bash
python main.py
```

O bot enviará o embed de verificação automaticamente ao iniciar.

---

## ⚙️ Configuração do `.env`

| Variável | Descrição |
|---|---|
| `DISCORD_TOKEN` | 🔑 Token do bot Discord |
| `GUILD_ID` | 🛡️ ID do servidor autorizado — o bot sai de qualquer outro automaticamente |
| `CANAL_VERIFICACAO_ID` | 📢 ID do canal onde o embed de verificação será enviado |
| `CARGO_VERIFICADO_ID` | ✅ ID do cargo dado ao usuário após verificação |
| `CARGO_INICIAL_ID` | 🎭 (Opcional) ID do cargo dado ao entrar, removido após verificar |
| `CANAL_LOGS_ID` | 📋 (Opcional) ID do canal de logs de verificação |
| `MIN_DIAS_CONTA` | 📅 Idade mínima da conta em dias (padrão: `7`) |
| `CAPTCHA_HABILITADO` | 🧩 Habilitar captcha visual — `true` ou `false` (padrão: `true`) |
| `TENTATIVAS_CAPTCHA` | 🔁 Número de tentativas — `0` para ilimitado (padrão: `3`) |

---

## 🛡️ Sistema de segurança — whitelist de servidor

O bot só opera no servidor cujo ID estiver em `GUILD_ID`. Se alguém convidar o bot para outro servidor, ele **sai automaticamente**.

Isso previne que pessoas mal-intencionadas usem o bot em ambientes fora do seu controle. É fortemente recomendado preencher essa variável antes de colocar o bot no ar.

Deixe vazio para desativar a restrição.

---

## 🎮 Fluxo de verificação

1. O bot envia um embed no canal configurado com o botão **Verificar**
2. O usuário clica no botão
3. O bot verifica se a conta tem a idade mínima configurada
4. Se o captcha estiver habilitado, uma imagem com 6 caracteres é enviada
5. O usuário clica em **Responder** e digita os caracteres no campo que aparece
6. Após acertar, o bot remove o cargo inicial (se configurado) e dá o cargo verificado
7. A verificação é registrada no banco de dados e logada no canal de logs (se configurado)

---

## 💬 Dúvidas

Qualquer dúvida, me chama no Discord: **Rodopoulos**

> Dica: tente incluir sua dúvida já na primeira mensagem — economiza tempo dos dois. ([nohello.net/pt-br](https://nohello.net/pt-br/))

🤝 Tem algum projeto em mente, independente do tamanho? Me chame no Discord: **Rodopoulos**
