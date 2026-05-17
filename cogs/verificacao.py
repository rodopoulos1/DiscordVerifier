import io
import os
import sqlite3
from datetime import datetime, timezone

import discord
from discord import app_commands
from discord.ext import commands

from utils.captcha import gerar_captcha, gerar_texto

CANAL_VERIFICACAO_ID = int(os.getenv("CANAL_VERIFICACAO_ID", "0"))
CARGO_VERIFICADO_ID  = int(os.getenv("CARGO_VERIFICADO_ID", "0"))
CARGO_INICIAL_ID     = int(os.getenv("CARGO_INICIAL_ID", "0"))
CANAL_LOGS_ID        = int(os.getenv("CANAL_LOGS_ID", "0"))
MIN_DIAS_CONTA       = int(os.getenv("MIN_DIAS_CONTA", "7"))
CAPTCHA_HABILITADO   = os.getenv("CAPTCHA_HABILITADO", "true").lower() == "true"
TENTATIVAS_CAPTCHA   = int(os.getenv("TENTATIVAS_CAPTCHA", "3"))

DB_PATH = "./database/verificados.db"


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.execute("""
        CREATE TABLE IF NOT EXISTS verificados (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id          INTEGER NOT NULL,
            username         TEXT    NOT NULL,
            data_verificacao TEXT    NOT NULL
        )
    """)
    con.execute("""
        CREATE TABLE IF NOT EXISTS painel (
            id     INTEGER PRIMARY KEY CHECK (id = 1),
            msg_id INTEGER NOT NULL
        )
    """)
    con.commit()
    con.close()


def salvar_verificado(user_id: int, username: str):
    con = sqlite3.connect(DB_PATH)
    con.execute(
        "INSERT INTO verificados (user_id, username, data_verificacao) VALUES (?, ?, ?)",
        (user_id, username, datetime.now(timezone.utc).isoformat()),
    )
    con.commit()
    con.close()


def carregar_msg_id() -> int | None:
    con = sqlite3.connect(DB_PATH)
    row = con.execute("SELECT msg_id FROM painel WHERE id = 1").fetchone()
    con.close()
    return row[0] if row else None


def salvar_msg_id(msg_id: int):
    con = sqlite3.connect(DB_PATH)
    con.execute(
        "INSERT INTO painel (id, msg_id) VALUES (1, ?) ON CONFLICT(id) DO UPDATE SET msg_id = excluded.msg_id",
        (msg_id,),
    )
    con.commit()
    con.close()


def criar_embed_verificacao() -> discord.Embed:
    return discord.Embed(
        title="🔐 Verificação",
        description=(
            "Olá! Para ter acesso ao servidor você precisa **se verificar**. "
            "O processo é rápido e leva menos de **1 minuto**. ✅\n\n"
            "🔒 Seus dados não são armazenados\n"
            "📋 Basta resolver um captcha simples\n"
            "🎉 Após verificar, você terá acesso a todos os canais\n\n"
            "Clique no botão abaixo para começar."
        ),
        color=discord.Color.green(),
    )


class RespostaCaptchaModal(discord.ui.Modal, title="Captcha"):
    resposta = discord.ui.TextInput(
        label="Digite os caracteres da imagem",
        placeholder="Ex: A3BX9K",
        min_length=6,
        max_length=6,
    )

    def __init__(self, cog: "VerificacaoCog"):
        super().__init__()
        self._cog = cog

    async def on_submit(self, interaction: discord.Interaction):
        await self._cog.processar_resposta_captcha(interaction, self.resposta.value.upper())


class BotaoResponderCaptcha(discord.ui.View):
    def __init__(self, cog: "VerificacaoCog"):
        super().__init__(timeout=60)
        self._cog = cog

    @discord.ui.button(label="Responder", style=discord.ButtonStyle.primary)
    async def responder(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(RespostaCaptchaModal(self._cog))


class BotaoVerificar(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="✅ Verificar", style=discord.ButtonStyle.success, custom_id="verificar_btn")
    async def verificar(self, interaction: discord.Interaction, button: discord.ui.Button):
        cog = interaction.client.get_cog("VerificacaoCog")
        await cog.iniciar_verificacao(interaction)


class VerificacaoCog(commands.Cog, name="VerificacaoCog"):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self._captchas: dict[int, dict] = {}
        self._view_adicionada = False

    @commands.Cog.listener()
    async def on_ready(self):
        init_db()

        if not self._view_adicionada:
            self.bot.add_view(BotaoVerificar())
            self._view_adicionada = True

        guild_id = int(os.getenv("GUILD_ID", "0"))
        if guild_id:
            guild_obj = discord.Object(id=guild_id)
            self.bot.tree.copy_global_to(guild=guild_obj)
            await self.bot.tree.sync(guild=guild_obj)

        await self._setup_painel()

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        if not CARGO_INICIAL_ID:
            return
        cargo = member.guild.get_role(CARGO_INICIAL_ID)
        if cargo:
            try:
                await member.add_roles(cargo, reason="Cargo inicial ao entrar")
            except discord.Forbidden:
                print(f"[DISCORD VERIFIER] Sem permissão para dar cargo inicial a {member}")

    async def _setup_painel(self):
        canal = self.bot.get_channel(CANAL_VERIFICACAO_ID)
        if canal is None:
            print(f"[DISCORD VERIFIER] Canal de verificação {CANAL_VERIFICACAO_ID} não encontrado.")
            return

        embed  = criar_embed_verificacao()
        view   = BotaoVerificar()
        msg_id = carregar_msg_id()

        if msg_id:
            try:
                msg = await canal.fetch_message(msg_id)
                await msg.edit(embed=embed, view=view)
                print("[DISCORD VERIFIER] Painel de verificação atualizado.")
                return
            except discord.NotFound:
                print("[DISCORD VERIFIER] Mensagem anterior não encontrada, enviando nova.")

        msg = await canal.send(embed=embed, view=view)
        salvar_msg_id(msg.id)
        print("[DISCORD VERIFIER] Painel de verificação enviado.")

    async def iniciar_verificacao(self, interaction: discord.Interaction):
        membro = interaction.user
        guild  = interaction.guild

        cargo_verificado = guild.get_role(CARGO_VERIFICADO_ID)
        if cargo_verificado and cargo_verificado in membro.roles:
            await interaction.response.send_message("✅ Você já foi verificado.", ephemeral=True)
            return

        dias_conta = (datetime.now(timezone.utc) - membro.created_at).days
        if dias_conta < MIN_DIAS_CONTA:
            await interaction.response.send_message(
                f"⏳ Sua conta precisa ter pelo menos **{MIN_DIAS_CONTA} dias**. "
                f"A sua tem **{dias_conta} dia{'s' if dias_conta != 1 else ''}**.",
                ephemeral=True,
            )
            return

        if not CAPTCHA_HABILITADO:
            await self._concluir_verificacao(interaction, membro, guild)
            return

        gabarito = gerar_texto()
        imagem   = gerar_captcha(gabarito)
        self._captchas[membro.id] = {"gabarito": gabarito, "tentativas": 0}

        tentativas_txt = (
            f"Você tem **{TENTATIVAS_CAPTCHA} tentativas**."
            if TENTATIVAS_CAPTCHA > 0
            else "Tentativas ilimitadas."
        )
        arquivo = discord.File(fp=io.BytesIO(imagem), filename="captcha.png")
        await interaction.response.send_message(
            content=f"🔐 Digite os **6 caracteres** da imagem abaixo.\n{tentativas_txt}",
            file=arquivo,
            view=BotaoResponderCaptcha(self),
            ephemeral=True,
        )

    async def processar_resposta_captcha(self, interaction: discord.Interaction, resposta: str):
        membro = interaction.user
        guild  = interaction.guild
        dados  = self._captchas.get(membro.id)

        if not dados:
            await interaction.response.send_message(
                "⏱️ Sessão expirada. Clique em **Verificar** novamente.", ephemeral=True
            )
            return

        if resposta == dados["gabarito"]:
            self._captchas.pop(membro.id, None)
            await self._concluir_verificacao(interaction, membro, guild)
            return

        dados["tentativas"] += 1

        if TENTATIVAS_CAPTCHA > 0 and dados["tentativas"] >= TENTATIVAS_CAPTCHA:
            self._captchas.pop(membro.id, None)
            await interaction.response.send_message(
                "❌ Tentativas esgotadas. Clique em **Verificar** novamente para tentar.",
                ephemeral=True,
            )
            return

        restantes     = TENTATIVAS_CAPTCHA - dados["tentativas"] if TENTATIVAS_CAPTCHA > 0 else None
        msg_restantes = f" Tentativas restantes: **{restantes}**." if restantes is not None else ""

        novo_gabarito     = gerar_texto()
        nova_imagem       = gerar_captcha(novo_gabarito)
        dados["gabarito"] = novo_gabarito

        arquivo = discord.File(fp=io.BytesIO(nova_imagem), filename="captcha.png")
        await interaction.response.send_message(
            content=f"❌ Resposta incorreta.{msg_restantes}\n\nTente novamente:",
            file=arquivo,
            view=BotaoResponderCaptcha(self),
            ephemeral=True,
        )

    async def _concluir_verificacao(
        self,
        interaction: discord.Interaction,
        membro: discord.Member,
        guild: discord.Guild,
    ):
        cargo_verificado = guild.get_role(CARGO_VERIFICADO_ID)
        if cargo_verificado is None:
            await interaction.response.send_message(
                "⚠️ Cargo de verificação não encontrado. Contate um administrador.", ephemeral=True
            )
            return

        cargo_inicial = guild.get_role(CARGO_INICIAL_ID) if CARGO_INICIAL_ID else None

        try:
            if cargo_inicial and cargo_inicial in membro.roles:
                await membro.remove_roles(cargo_inicial, reason="Verificação concluída")
            await membro.add_roles(cargo_verificado, reason="Verificação concluída")
        except discord.Forbidden:
            await interaction.response.send_message(
                "⚠️ Não foi possível atribuir seu cargo. Contate um administrador.", ephemeral=True
            )
            return

        salvar_verificado(membro.id, str(membro))
        await interaction.response.send_message("✅ Verificado com sucesso! Bem-vindo. 🎉", ephemeral=True)

        if CANAL_LOGS_ID:
            canal_logs = self.bot.get_channel(CANAL_LOGS_ID)
            if canal_logs:
                embed = discord.Embed(
                    title="✅ Usuário verificado",
                    color=discord.Color.green(),
                    timestamp=datetime.now(timezone.utc),
                )
                embed.set_thumbnail(url=membro.display_avatar.url)
                embed.add_field(name="Usuário", value=f"{membro.mention} (`{membro}`)", inline=False)
                embed.add_field(name="ID", value=str(membro.id), inline=True)
                embed.add_field(name="Conta criada", value=f"<t:{int(membro.created_at.timestamp())}:R>", inline=True)
                await canal_logs.send(embed=embed)

    @app_commands.command(name="autorizar", description="Verifica um usuário manualmente.")
    @app_commands.describe(usuario="Usuário a ser verificado")
    @app_commands.checks.has_permissions(administrator=True)
    async def autorizar(self, interaction: discord.Interaction, usuario: discord.Member):
        cargo_verificado = interaction.guild.get_role(CARGO_VERIFICADO_ID)
        if cargo_verificado and cargo_verificado in usuario.roles:
            await interaction.response.send_message(f"✅ {usuario.mention} já está verificado.", ephemeral=True)
            return
        await self._concluir_verificacao(interaction, usuario, interaction.guild)

    @autorizar.error
    async def autorizar_error(self, interaction: discord.Interaction, error: app_commands.AppCommandError):
        if isinstance(error, app_commands.MissingPermissions):
            await interaction.response.send_message("🚫 Você não tem permissão para usar este comando.", ephemeral=True)


async def setup(bot: commands.Bot):
    await bot.add_cog(VerificacaoCog(bot))
