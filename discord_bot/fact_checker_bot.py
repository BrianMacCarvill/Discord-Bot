import os
import discord
from dotenv import load_dotenv
from utils.gemini_wrapper import gemini_wrapper

load_dotenv()
TOKEN = os.getenv('DISCORD_BOT_TOKEN')

intents = discord.Intents.default()
intents.message_content = True  
intents.messages = True         
intents.guilds = True           

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot is ready! Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if client.user in message.mentions:

        if message.reference and isinstance(message.reference.resolved, discord.Message):

            content = message.reference.resolved.clean_content
        else:

            content = message.clean_content

        response = gemini_wrapper(content)
        await message.channel.send(response)

client.run(TOKEN)