import requests 
from dotenv import load_dotenv
import os
import json
from rich.progress import Progress 
load_dotenv()
API_KEY = os.getenv("RIOT_API_KEY")
# https://developer.riotgames.com/apis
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
    # try:
    #     with open("match_ids.json", 'a') as f:
    #         json.dump(data, f, indent=3)
    # except OSError as error: 
    #     print(f"{error}.. creating new file")
    #     with open("match_ids.json", 'w') as f:
    #         json.dump(data, f, indent=3)
    return data 

# def append_match_ids():




def write_match_data():
    match_ids = get_match_ids() 
    headers = {"X-Riot-Token": API_KEY}
    for match in match_ids:
        url = f"https://americas.api.riotgames.com/lol/match/v5/matches/{match}"
        headers = {"X-Riot-Token": API_KEY}
        response = requests.get(url, headers=headers)
        data = response.json() 
        with open(f"match_data/{match}.json", 'w') as f:
            json.dump(data, f,indent=3)
        print(f"{match} written")
    
    print("success")

