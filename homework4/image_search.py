import matplotlib.pyplot as plt
from PIL import Image
from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Img


class ImageSearch:
    def __init__(self, engine, model):
        self.engine = engine
        self.model = model

    def __call__(self, image_description: str, k: int, max_images: int | None = None):
        found_images = self.find_similar_images(image_description, k, max_images)
        self.display_images(found_images)

    def find_similar_images(
        self, image_description: str, k: int, max_images: int | None = None
    ):
        if max_images is not None and max_images < 1:
            raise ValueError("max_images must be greater than zero")

        image_embedding = self.model.encode(image_description)

        query = select(Img.image_path)
        if max_images is not None:
            subset_ids = select(Img.id).order_by(Img.id).limit(max_images)
            query = query.where(Img.id.in_(subset_ids))

        query = query.order_by(Img.embedding.cosine_distance(image_embedding)).limit(k)
        with Session(self.engine) as session:
            result = session.scalars(query).all()

        return result

    def display_images(self, images):
        _, axes = plt.subplots(1, len(images), figsize=(15, 5), squeeze=False)

        for i, img_path in enumerate(images):
            img = Image.open(img_path)
            axes[0, i].imshow(img)
            axes[0, i].axis("off")
            axes[0, i].set_title(f"Image {i + 1}")

        plt.show()
