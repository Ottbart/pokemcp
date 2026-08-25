from mcp.server import MCPServer
import requests

mcp = MCPServer("pokemcp")

pokeUrl = "https://pokeapi.co/api/v2/"

@mcp.tool()
def get_pokemon(name: str) -> dict:
    """
    Retrieve information about a specific Pokémon by name.
    Each Pokémon belongs to a specific species but may take on a variant which makes 
    it differ from other Pokémon of the same species, such as base stats, available 
    abilities and typings
    """
    pokemon = name.lower()
    endpoint = "pokemon/"
    response = requests.get(f"{pokeUrl}{endpoint}{pokemon}")
    if response.status_code > 299:
        return {"error": "Pokémon not found."}
    else:
        return response.json()

@mcp.tool()
def get_pokemon_encounters(name: str) -> list:
    """
    Get encounter information for a specific Pokémon by name.
    Pokémon Location Areas are ares where Pokémon can be found.
    """
    pokemon = name.lower()
    endpoint = f"pokemon/{pokemon}/encounters"

    response = requests.get(f"{pokeUrl}{endpoint}")
    if response.status_code > 299:
        return {"error": "Pokémon not found."}
    else:
        return response.json()

@mcp.tool()
def get_pokemon_abilities(ability: str) -> list:
    """
    Abilities provide passive effects for Pokémon in battle or in the overworld. 
    Pokémon have multiple possible abilities but can have only one ability at a time.
    """
    ability = ability.lower()
    endpoint = f"ability/"

    response = requests.get(f"{pokeUrl}{endpoint}{ability}")
    if response.status_code > 299:
        return {"error": "Pokémon not found."}
    else:
        data = response.json()
        return data