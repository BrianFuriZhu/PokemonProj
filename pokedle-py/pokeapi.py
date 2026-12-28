import requests



def get_pokemon(pokemon_id: int) -> dict:
    resp = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}", timeout=10)
    resp.raise_for_status()
    data = resp.json()
    types = []
    for item in data["types"]:
        types.append(item["type"]["name"])
    
    
    return {
    "id": data["id"],
    "name": data["name"],
    "types": types,
    "height": data["height"],
    "weight": data["weight"],
    "sprite": data["sprites"]["other"]["official-artwork"]["front_default"],
    }




def get_species(pokemon_id: int) -> dict:
    resp = requests.get(
        f"https://pokeapi.co/api/v2/pokemon-species/{pokemon_id}",
        timeout=10,
    )
    resp.raise_for_status()
    data = resp.json()

    flavor_text = next(
        (entry["flavor_text"] for entry in data["flavor_text_entries"]
         if entry["language"]["name"] == "en"),
        None,
    )
    genus = next(
        (entry["genus"] for entry in data["genera"]
         if entry["language"]["name"] == "en"),
        None,
    )

    return {
        "flavor-text": flavor_text,
        "genus": genus,
        "color": data["color"]["name"],
    }