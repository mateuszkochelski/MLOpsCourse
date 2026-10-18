import numpy as np
from sqlalchemy.orm import Session

from db import engine
from lab4.models import Base, Images
from queries import find_k_images, insert_image


def main():
    Base.metadata.create_all(engine)

    N = 100
    for i in range(N):
        image_path = f"image_{i}.jpg"
        image_embedding = np.random.rand(512).tolist()
        insert_image(engine, image_path, image_embedding)

    with Session(engine) as session:
        image = session.query(Images).first()

    k = 10
    similar_images = find_k_images(engine, k, image)
    print(similar_images)


if __name__ == "__main__":
    main()
