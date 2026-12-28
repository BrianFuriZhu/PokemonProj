import pokeapi as poke
import random



random_id = random.randint(1,151)
random_poke = poke.get_pokemon(random_id)

print("---Welcome to PokéPedia---\n Try to guess the pokemon!")
print(f"Hint: {random_poke["id"]}")

if input("Your Answer: ").strip().lower() == random_poke["name"]:
    print(f"Congrajulations! {random_poke["name"]} is the mystery pokemon!")
    
else:
    print("You Guessed Wrong")