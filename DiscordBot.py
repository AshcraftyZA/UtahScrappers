
import os
import discord
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

intents = discord.Intents.default()
client = discord.Client(intents=intents)
async def send_record_alert(link):
    channel = client.get_channel(CHANNEL_ID)
    if channel is None:
        channel = await client.fetch_channel(CHANNEL_ID)
    message = f"{link}"
    await channel.send(message)
    print(f"Alert sent for: {link}")
@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
def main():
    if not TOKEN:
        raise ValueError(
            "BOT_TOKEN is missing. Check your .env file first."
        )

    client.run(TOKEN)
if __name__ == "__main__":
    main()
