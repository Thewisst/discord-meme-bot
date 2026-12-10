"""Bot de Discord que publica un meme aleatorio con el comando !meme."""

from __future__ import annotations

import logging
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

from memes import MemeError, fetch_meme

load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("memebot")

intents = discord.Intents.default()
intents.message_content = True  # requisito para comandos con prefijo

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


@bot.event
async def on_ready() -> None:
    log.info("Conectado como %s (%s)", bot.user, bot.user.id if bot.user else "?")


@bot.command(name="meme", help="Publica un meme aleatorio.")
@commands.cooldown(1, 5, commands.BucketType.user)
async def meme(ctx: commands.Context) -> None:
    try:
        url = await fetch_meme()
    except MemeError as exc:
        await ctx.reply(str(exc))
        return
    await ctx.reply(url)


@meme.error
async def meme_error(ctx: commands.Context, error: commands.CommandError) -> None:
    if isinstance(error, commands.CommandOnCooldown):
        await ctx.reply(f"Espera {error.retry_after:.0f} s antes de pedir otro meme.")
    else:
        log.exception("Error inesperado en !meme", exc_info=error)
        await ctx.reply("Algo falló por mi lado.")


@bot.command(name="ayuda", help="Muestra los comandos disponibles.")
async def ayuda(ctx: commands.Context) -> None:
    await ctx.reply("Comandos:\n`!meme` — meme aleatorio\n`!ayuda` — esta lista")


def main() -> None:
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        raise SystemExit(
            "Falta DISCORD_TOKEN. Copia .env.example a .env y pega tu token."
        )
    bot.run(token)


if __name__ == "__main__":
    main()
