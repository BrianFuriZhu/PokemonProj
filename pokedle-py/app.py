import random

import pokeapi as poke
import streamlit as st


if "pokemon" not in st.session_state:
    pokemon_id = random.randint(1, 151)
    st.session_state.pokemon = poke.get_pokemon(pokemon_id)
    st.session_state.species = poke.get_species(pokemon_id)
    st.session_state.guesses = 0
    st.session_state.game_over = False

pokemon = st.session_state.pokemon
species = st.session_state.species

st.title("PokéPedia")
st.write("Try to guess the Pokémon!")

sprite_url = pokemon["sprite"]

if st.session_state.game_over:
    st.image(sprite_url, width=250)
else:
    st.markdown(
        f'<img src="{sprite_url}" width="250" style="filter: brightness(0);">',
        unsafe_allow_html=True,
    )

with st.form("guess_form"):
    guess = st.text_input("Your guess").strip().lower()
    submitted = st.form_submit_button("Guess")

if submitted and not st.session_state.game_over:
    if guess == pokemon["name"].lower():
        st.session_state.game_over = True
        st.rerun()
    else:
        st.session_state.guesses += 1
        st.error("That's not the Pokémon. Try again!")

if not st.session_state.game_over:
    guesses = st.session_state.guesses

    if guesses >= 1:
        st.write(f"Types: {', '.join(pokemon['types'])}")
        st.write(f"Color: {species['color']}")

    if guesses >= 2:
        st.write(f"Genus: {species['genus']}")

    if guesses >= 3:
        flavor_text = species["flavor-text"] or ""
        censored_text = flavor_text.lower().replace(
            pokemon["name"].lower(), "_____"
        )
        st.write(f"Flavor text: {censored_text}")
else:
    st.success(
        f"Correct! The Pokémon is {pokemon['name'].title()}. "
        f"You guessed in {st.session_state.guesses + 1} tries!"
    )
    if st.button("Play Again"):
        st.session_state.clear()
        st.rerun()