from db import engine
from game_queries import find_game, insert_games
from models import Base
from steam_data import load_games_dataset


def main():
    dataset = load_games_dataset()

    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    insert_games(engine, dataset)

    game = find_game(
        engine, "This is a game about a hero who saves the world", price=10
    )
    print(f"Game: {game.name}")
    print(f"Description: {game.description}")

    game = find_game(engine, game_description="Home decorating", price=20)
    print(f"Game: {game.name}")
    print(f"Description: {game.description}")

    game = find_game(engine, game_description="Home decorating", mac=True, price=5)
    print(f"Game: {game.name}")
    print(f"Description: {game.description}")


if __name__ == "__main__":
    main()
