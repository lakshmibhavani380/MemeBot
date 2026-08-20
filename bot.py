import discord
import requests
import os

def get_meme():
    response = requests.get("https://meme-api.com/gimme")
    data = response.json()
    return data["url"]


class MyClient(discord.Client):

    async def on_ready(self):
        print(f"Logged in as {self.user}")

    async def on_message(self, message):

        if message.author == self.user:
            return

        if message.content.startswith("$meme"):
            meme = get_meme()
            await message.channel.send(meme)


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)

client.run(os.getenv("DISCORD_TOKEN"))