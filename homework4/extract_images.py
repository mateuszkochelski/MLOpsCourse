import polars as pl

images = pl.read_csv("images/metadata/images.csv")

paths = images.filter(
    (pl.col("height") >= 1000) & (pl.col("width") >= 1000)
).with_columns((pl.lit("images/") + pl.col("path")).alias("path"))

paths.write_csv("images/paths.csv")
