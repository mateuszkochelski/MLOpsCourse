# Homework 4

I used CLIP to search for product images using text descriptions. I calculated embeddings for 342,878 images and saved them in Postgres.

## Files

- `extract_images.py` reads the metadata and keeps images with width and height of at least 1000 pixels.
- `vectorscale_db/` contains the Docker Compose setup and SQL script for Postgres with vectorscale.
- `db.py` connects to the database, and `models.py` defines the images table.
- `vectorize_images.py` calculates embeddings in batches and saves them to the database.
- `fill_postgres.py` runs the vectorization. It skips it if the table already has data.
- `image_search.py` searches by cosine distance and displays the images. `max_images` limits the search to the first N records by ID.
- `main.py` runs example searches.
- `experiments.ipynb` contains my tests, displayed results and comments.

## Model

I used `sentence-transformers/clip-ViT-B-32`. It creates 512-dimensional vectors for both text and images, so they can be compared.

ViT means Vision Transformer, B means Base, and 32 means the image is split into 32 × 32 pixel patches. Base means the image encoder has 12 Transformer layers with a hidden size of 768. The final CLIP embedding has 512 dimensions.

## Results

I tested a white game controller, a red ceramic coffee mug and a black leather backpack with 1,000, 10,000 and 100,000 images.

The results are good. With 100,000 images, the model found products that matched the queries. For smaller datasets, it depended on whether the product was included. For example, it found a mug among just 1,000 images, but it was not red.

A larger dataset is more likely to include the product we are looking for. In my tests, larger datasets usually gave better results.
