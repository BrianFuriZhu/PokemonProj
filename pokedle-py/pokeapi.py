import requests



def get_pokemon(pokemon_id: int) -> dict:
    resp = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}", timeout=10)
    resp.raise_for_status()
    return resp.json() 

