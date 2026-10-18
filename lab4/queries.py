from sqlalchemy import Engine, select
from sqlalchemy.orm import Session

from models import Images


def insert_image(engine: Engine, image_path: str, image_embedding: list[float]):
    with Session(engine) as session:
        image = Images(image_path=image_path, image_embedding=image_embedding)
        session.add(image)
        session.commit()


def find_k_images(engine: Engine, k: int, original_image: Images) -> list[Images]:
    with Session(engine) as session:
        result = (
            session.execute(
                select(Images)
                .order_by(
                    Images.image_embedding.cosine_distance(
                        original_image.image_embedding
                    )
                )
                .limit(k),
                execution_options={"prebuffer_rows": True},
            )
            .scalars()
            .all()
        )
        return result


def find_images_with_similarity_score_greater_than(
    engine: Engine, similarity_score: float, original_image: Images
) -> list[Images]:
    with Session(engine) as session:
        result = (
            session.execute(
                select(Images).filter(
                    (
                        1
                        - Images.image_embedding.cosine_distance(
                            original_image.image_embedding
                        )
                    )
                    > similarity_score
                ),
                execution_options={"prebuffer_rows": True},
            )
            .scalars()
            .all()
        )
        return result
