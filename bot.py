import discord
import openai
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Get API keys from environment variables
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = OPENAI_API_KEY

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    user_msg = message.content.strip()
    if not user_msg:
        return

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a funny, chill Bangladeshi Discord bot who replies in Banglish (Bangla + English mix)."},
                {"role": "user", "content": user_msg}
            ],
            max_tokens=150
        )

        reply = response['choices'][0]['message']['content']
        await message.channel.send(reply)

    except Exception as e:
        # Show real error in Discord for debugging
        await message.channel.send(f"Areh bhai, kichu problem hoise 😅\nError: {e}")
        print("Error:", e)

# Run the bot
bot.run(DISCORD_TOKEN)

