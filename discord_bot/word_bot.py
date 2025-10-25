import os
import discord
from dotenv import load_dotenv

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
    
    print(dir(message))
    
    print(message.author)

    print("New message:", message.content)
    
    vowels = 'aeiou'
    constant = 'bcdfghjklmnpqrstvwxyz'
    
    vowel_count = 0
    constant_count = 0

    async for msg in message.channel.history(limit=10):
        if message.author==msg.author:
            print(f"{msg.author}: {msg.clean_content}")
            
            for c in msg.clean_content:
                if c in vowels:
                    vowel_count += 1
                elif c in constant:
                    constant_count += 1

    if client.user in message.mentions:
        await message.channel.send(
            f"The number of constants are {constant_count} and the number of vowels are {vowel_count} in your last 10 messages"
        )

client.run(TOKEN)