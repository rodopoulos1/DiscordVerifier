import asyncio
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()


def _print_banner():
    from colorama import init, Fore, Style
    init(autoreset=True)
    banner = r"""
    ____  _                          __
   / __ \(_)_____________  _________/ /
  / / / / / ___/ ___/ __ \/ ___/ __  /
 / /_/ / (__  ) /__/ /_/ / /  / /_/ /
/_____/_/____/\___/\____/_/   \__,_/

 _    __          _ _____
| |  / /__  _____(_) __(_)__  _____
| | / / _ \/ ___/ / /_/ / _ \/ ___/
| |/ /  __/ /  / / __/ /  __/ /
|___/\___/_/  /_/_/ /_/\___/_/

        — by Rodopoulos —
"""
    print(Fore.BLUE + banner + Style.RESET_ALL)

TOKEN    = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "0"))

intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    if GUILD_ID:
        for guild in list(bot.guilds):
            if guild.id != GUILD_ID:
                print(f"[DISCORD VERIFIER] Saindo do servidor não autorizado: {guild.name} ({guild.id})")
                await guild.leave()
    print(f"[DISCORD VERIFIER] Online como {bot.user}")


@bot.event
async def on_guild_join(guild: discord.Guild):
    if GUILD_ID and guild.id != GUILD_ID:
        print(f"[DISCORD VERIFIER] Saindo do servidor não autorizado: {guild.name} ({guild.id})")
        await guild.leave()


async def main():
    async with bot:
        await bot.load_extension("cogs.verificacao")
        await bot.start(TOKEN)


_print_banner()
asyncio.run(main())
