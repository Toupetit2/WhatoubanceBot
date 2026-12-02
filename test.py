import requests

# nbMembres, rank, nbGames https://api-ggtech.leagueoflegends.com/api/v2/public/hubs/tft-clubs-fr/teams/whatoubance

def in_wtb_club(riotID):
    url = "https://api-ggtech.leagueoflegends.com/api/v2/public/showcase/tft-clubs-fr/teamMembers?visible=true&perPage=-1&teamSlug=whatoubance"

    response = requests.get(url)

    if response.status_code != 200:
        print("Error GGtech API:", response.text, flush=True)
        return False

    data = response.json()["returnData"]["data"]

    target = riotID.strip().casefold()

    for player in data:
        display_name = player.get("displayName", "").strip().casefold()

        if display_name == target:
            return True

        for account in player.get("gameNicks", []):
            nick = account.get("nick", "").strip().casefold()

            if nick == target:
                return True

    return False
print(in_wtb_club("Toupetit2#WTB"))



