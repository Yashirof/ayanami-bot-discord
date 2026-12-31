"""Bot de Discord que responde com uma imagem quando é mencionado."""

import logging
import os
import random
from pathlib import Path

import discord
from discord import app_commands
from dotenv import load_dotenv

PASTA = Path(__file__).with_name("images")
FORMATOS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


class Sorteio:
    """Sorteia sem repetir até todas as imagens terem saído."""

    def __init__(self, pasta: Path):
        self.pasta = pasta
        self.fila: list[Path] = []

    def proxima(self) -> Path | None:
        while True:
            if not self.fila:
                self.fila = [p for p in self.pasta.iterdir() if p.suffix.lower() in FORMATOS]
                random.shuffle(self.fila)
                if not self.fila:
                    return None
            imagem = self.fila.pop()
            if imagem.exists():
                return imagem


class AyanamiBot(discord.Client):
    def __init__(self, pasta: Path = PASTA):
        super().__init__(intents=discord.Intents.default())
        self.sorteio = Sorteio(pasta)
        self.tree = app_commands.CommandTree(self)

        @self.tree.command(name="imagem", description="Envia uma imagem aleatória")
        @app_commands.checks.cooldown(1, 3)
        async def imagem(interacao: discord.Interaction):
            escolhida = self.sorteio.proxima()
            if escolhida:
                await interacao.response.send_message(file=discord.File(escolhida))
            else:
                await interacao.response.send_message("A pasta de imagens está vazia.", ephemeral=True)

        @self.tree.error
        async def erro(interacao: discord.Interaction, falha: app_commands.AppCommandError):
            if isinstance(falha, app_commands.CommandOnCooldown):
                await interacao.response.send_message("Calma, espere uns segundos.", ephemeral=True)
            else:
                logging.error("Erro no comando", exc_info=falha)

    async def setup_hook(self):
        await self.tree.sync()

    async def on_message(self, mensagem: discord.Message):
        # @everyone e @here não contam como menção ao bot
        if mensagem.author.bot or self.user not in mensagem.mentions:
            return
        escolhida = self.sorteio.proxima()
        if escolhida is None:
            return
        try:
            await mensagem.reply(file=discord.File(escolhida), mention_author=False)
        except discord.HTTPException as falha:
            logging.warning("Não consegui responder: %s", falha)


def main():
    load_dotenv()
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise SystemExit("Preencha DISCORD_TOKEN no arquivo .env.")
    AyanamiBot().run(token, root_logger=True)


if __name__ == "__main__":
    main()
