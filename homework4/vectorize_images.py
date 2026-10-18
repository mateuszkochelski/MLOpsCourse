from itertools import batched

from PIL import Image
from sqlalchemy.orm import Session
from tqdm import tqdm

from models import Img


def insert_images(engine, images):
    with Session(engine) as session:
        session.add_all(images)
        session.commit()


def vectorize_images(engine, model, image_paths, max_images, batch_size):
    with tqdm(total=max_images) as pbar:
        for images_paths_batch in batched(image_paths[:max_images], batch_size):
            images = [Image.open(path) for path in images_paths_batch]

            image_embeddings = model.encode(images, batch_size=batch_size)

            imgs = [
                Img(image_path=path, embedding=img_embedding)
                for (path, img_embedding) in zip(images_paths_batch, image_embeddings)
            ]

            insert_images(engine, imgs)

            pbar.update(len(imgs))
