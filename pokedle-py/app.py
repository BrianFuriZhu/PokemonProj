import pokeapi as poke
import random



random_id = random.randint(1,151)
random_poke = poke.get_pokemon(random_id)
pokespecies = poke.get_species(random_id)
game_active = False
print("---Welcome to PokéPedia---\n Try to guess the pokemon!")
print(f"Pokemon ID: {random_poke["id"]}")
guesses = 1
while not game_active:
    
    answer = input("Your Answer: ").strip().lower() == random_poke["name"]
    if answer:
        print(f"Congratulations! {random_poke["name"]} is the mystery pokemon!\n You guessed in {guesses} tries!")
        game_active = True
    
    elif not answer and guesses == 1:
        print(f"You Guessed Wrong\nHere's a hint: Type is {random_poke["types"]} and Color is {pokespecies["color"]}")
        guesses += 1
    elif not answer and guesses == 2:
            print(f"You Guessed Wrong\nHere's another hint: Genus is {pokespecies["genus"]}")
            guesses += 1
    elif not answer and guesses == 3:
                print(f"You Guessed Wrong\nHere's another hint: {pokespecies["flavor-text"].lower().replace(random_poke["name"].lower(), "_____")}")
                guesses += 1
    else:
        print("Try again")
        guesses += 1