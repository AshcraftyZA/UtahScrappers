
import asyncio
import json
import os

from DiscogsFunctions import (
    DiscogsConnection,
    DiscogsUtahSearch,
    DiscogsMessageCreator
)
from DiscordBot import client, send_record_alert, TOKEN

labelid = int(os.getenv("DISCOGS_STARTING_LABEL_ID"))
base_url = "https://api.discogs.com/labels/"
header = {
    "User-Agent": os.getenv("DISCOGS_USER_AGENT"),
    "Authorization": f"Discogs token={os.getenv('DISCOGS_TOKEN')}"
}
with open("utah_test.json") as file:
    utah_ids = json.load(file)

async def scan_discogs():
    global labelid
    while True:
        data = await asyncio.to_thread(
            DiscogsConnection, labelid, base_url, header
        )
        if data is not None:
            utah_search = DiscogsUtahSearch(data, utah_ids)
            final_message = DiscogsMessageCreator(utah_search)
            if final_message is not None:
                print(final_message)
                await send_record_alert(final_message)
                with open("utah_test.json", "w") as file:
                    json.dump(utah_ids, file, indent=2)
        labelid += 1
        print(f"Checking label ID: {labelid}")
        await asyncio.sleep(5)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    if not hasattr(client, "scanner_task"):
        client.scanner_task = asyncio.create_task(scan_discogs())

if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing. Check your .env file.")
    client.run(TOKEN)
