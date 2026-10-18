import polars as pl
import torch
from sentence_transformers import SentenceTransformer
from sqlalchemy import select
from sqlalchemy.orm import Session

from db import engine
from models import Base, Img
from vectorize_images import vectorize_images


def main():
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        if session.scalar(select(Img.id).limit(1)) is not None:
            print("The images table already contains data. Skipping vectorization.")
            return

    device = "mps" if torch.backends.mps.is_available() else "cpu"
    model = SentenceTransformer("sentence-transformers/clip-ViT-B-32", device=device)
    image_paths = pl.read_csv("images/paths.csv")["path"].to_list()

    vectorize_images(
        engine, model, image_paths, max_images=len(image_paths), batch_size=512
    )


if __name__ == "__main__":
    main()
