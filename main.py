import requests 
from dotenv import load_dotenv
import os
import json
from rich.progress import Progress 
load_dotenv()
API_KEY = os.getenv("RIOT_API_KEY")

progress = Progress()
progress.start() 
def get_puuid():
    url = f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/h12/00012"
    headers = {"X-Riot-Token": API_KEY}
    response = requests.get(url, headers=headers)
    data = response.json()
    puuid = data['puuid']
    return puuid

def get_match_ids():
    url = f"https://americas.api.riotgames.com/lol/match/v5/matches/by-puuid/{get_puuid()}/ids"
    headers = {"X-Riot-Token": API_KEY}
    response = requests.get(url, headers=headers)
    data = response.json()
    with open("match_ids.json", 'w') as f:
        json.dump(data, f, indent=3)
    print("success")
    return data 

    
def write_match_data():
    url = "https://americas.api.riotgames.com/lol/match/v5/matches/"