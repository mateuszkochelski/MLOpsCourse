from sqlalchemy import Engine, select
from sqlalchemy.orm import Session
from tqdm import tqdm

from embeddings import generate_embeddings
from models import Games


def insert_games(engine, dataset):
    with tqdm(total=len(dataset)) as pbar:
        for _, game in enumerate(dataset):
            game_description = game["detailed_description"] or ""
            game_embedding = generate_embeddings(game_description)
            name, windows, linux, mac, price = (
                game["name"],
                game["windows"],
                game["linux"],
                game["mac"],
                game["price"],
            )
            if name and game_description and price is not None:
                game = Games(
                    name=name,
                    description=game_description,
                    windows=windows,
                    linux=linux,
                    mac=mac,
                    price=price,
                    game_description_embedding=game_embedding,
                )
                with Session(engine) as session:
                    session.add(game)
                    session.commit()
            pbar.update(1)


def find_game(
    engine: Engine,
    game_description: str,
    windows: bool | None = None,
    linux: bool | None = None,
    mac: bool | None = None,
    price: int | None = None,
):
    with Session(engine) as session:
        game_embedding = generate_embeddings(game_description)

        query = select(Games).order_by(
            Games.game_description_embedding.cosine_distance(game_embedding)
        )

        if price:
            query = query.filter(Games.price <= price)
        if windows:
            query = query.filter(Games.windows)
        if linux:
            query = query.filter(Games.linux)
        if mac:
            query = query.filter(Games.mac)

        result = session.execute(query, execution_options={"prebuffer_rows": True})
        game = result.scalars().first()
        return game
