import torch
from sentence_transformers import SentenceTransformer

from db import engine
from image_search import ImageSearch


def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"

    model = SentenceTransformer("sentence-transformers/clip-ViT-B-32", device=device)

    search = ImageSearch(engine, model)
    descriptions = [
        "A red chair",
        "A wooden dining table",
        "A black desk lamp",
    ]
    subset_sizes = [1000, 10000, 100000]

    for description in descriptions:
        for max_images in subset_sizes:
            print(f"Query: {description} | Images: {max_images}")
            search(description, k=5, max_images=max_images)


if __name__ == "__main__":
    main()
