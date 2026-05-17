🌐 **Language / Idioma:** [English](README.en.md) · [Português](README.md)

📖 **First time here?** Check the [Complete beginner's tutorial](TUTORIAL.md) (Portuguese)

❓ **Something went wrong?** See the [FAQ and troubleshooting guide](FAQ.md) (Portuguese)

---

# 🔐 Discord Verifier

Discord member verification bot. When a user joins the server, they must click a button and solve a visual captcha to receive the verified member role.

All configuration is done through the `.env` file — no setup commands needed on Discord.

---

## ✨ Features

- 🔄 Verification embed sent automatically to the configured channel (persistent across restarts)
- 🧩 Visual captcha with 6 characters generated as an image
- 📅 Minimum Discord account age check
- 🎭 Optional initial role given on join, removed after verification
- 📋 Optional log of each verification in a dedicated channel
- 🛡️ `/autorizar` command to manually verify members (admin)
- 💾 All verified users recorded in a local SQLite database

---

## 🚀 Installation

```bash
git clone https://github.com/rodopoulos1/DiscordVerifier.git
cd DiscordVerifier
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` with your settings and run:

```bash
python main.py
```

The bot will automatically send the verification embed on startup.

---

## ⚙️ `.env` Configuration

| Variable | Description |
|---|---|
| `DISCORD_TOKEN` | 🔑 Your Discord bot token |
| `GUILD_ID` | 🛡️ ID of the authorized server — bot auto-leaves any other server |
| `CANAL_VERIFICACAO_ID` | 📢 ID of the channel where the verification embed will be sent |
| `CARGO_VERIFICADO_ID` | ✅ ID of the role given after successful verification |
| `CARGO_INICIAL_ID` | 🎭 (Optional) ID of the role given on join, removed after verification |
| `CANAL_LOGS_ID` | 📋 (Optional) ID of the verification log channel |
| `MIN_DIAS_CONTA` | 📅 Minimum account age in days (default: `7`) |
| `CAPTCHA_HABILITADO` | 🧩 Enable visual captcha — `true` or `false` (default: `true`) |
| `TENTATIVAS_CAPTCHA` | 🔁 Number of attempts — `0` for unlimited (default: `3`) |

---

## 🛡️ Security system — server whitelist

The bot only operates in the server whose ID is set in `GUILD_ID`. If someone invites the bot to another server, it **automatically leaves**.

This prevents unauthorized use of the bot in environments outside your control. It is strongly recommended to fill in this variable before going live.

Leave empty to disable the restriction.

---

## 🎮 Verification flow

1. The bot sends an embed in the configured channel with a **Verify** button
2. The user clicks the button
3. The bot checks if the account meets the minimum age requirement
4. If captcha is enabled, an image with 6 characters is sent
5. The user clicks **Reply** and types the characters in the prompt
6. After a correct answer, the bot removes the initial role (if configured) and assigns the verified role
7. The verification is saved to the database and logged in the log channel (if configured)

---

## 💬 Questions

Feel free to reach out on Discord: **Rodopoulos**

> Tip: try to include your question in the first message — saves time for both of us. ([nohello.net](https://nohello.net/en/))

🤝 Have a project in mind, no matter the size? Hit me up on Discord: **Rodopoulos**
