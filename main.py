import discord
import os

TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"ログインしました: {client.user}")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    await message.channel.send(
        "https://raw.githubusercontent.com/YudazeTechnologyTeams/image/refs/heads/main/image.png"
    )

client.run(TOKEN)