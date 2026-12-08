import os
import discord
from discord import app_commands
from discord.ext import commands


class RPBot(commands.Bot):

  def __init__(self):
    intents = discord.Intents.all()
    super().__init__(command_prefix="!", intents=intents)

  async def setup_hook(self):
    await self.tree.sync()


bot = RPBot()


@bot.event
async def on_ready():
  print(f"✅ Gelukt! {bot.user} is nu ONLINE!")


@bot.tree.command(name="test", description="Test of de bot werkt")
async def test(interaction: discord.Interaction):
  await interaction.response.send_message("De RP-bot staat 24/7 online! 🚀")


bot.run(os.getenv("DISCORD_TOKEN"))
