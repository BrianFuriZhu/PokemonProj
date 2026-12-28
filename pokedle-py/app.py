import pokeapi as poke


pikachu = poke.get_pokemon(25)

print(pikachu["id"])