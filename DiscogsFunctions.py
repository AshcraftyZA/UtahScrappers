
import requests
import json
import pandas as pd
import time
import os

labelid = os.getenv("DISCOGS_STARTING_LABEL_ID")

base_url = "https://api.discogs.com/labels/"
header = {
    "User-Agent": os.getenv("DISCOGS_USER_AGENT"),
    "Authorization": f"Discogs token={os.getenv('DISCOGS_TOKEN')}"
}
with open("ENTER_REFERENCE_JSON_HERE") as file:
    utah_ids = json.load(file)

def DiscogsConnection(ID, url, head):
    megaurl = url + str(ID)
    res = requests.get(megaurl, headers=head)
    if res.status_code != 200:
        print("connection error")
        return None
    return res.json()

def DiscogsUtahSearch(data, utah_ids):
    search_terms = [
        "ENTER_LABEL_SEARCH_TERMS_HERE"
    ]
    profile = data.get("profile", "")
    for term in search_terms:
        if term in profile:
            label_id = data.get("id")
            if label_id in utah_ids:
                return 0
            utah_ids.append(label_id)
            return label_id
    return 0

def DiscogsMessageCreator(id_num):
    if id_num == 0:
        return None
    else:
        return f"Found a new label! Check it out to make sure: https://www.discogs.com/labels/{id_num}"
