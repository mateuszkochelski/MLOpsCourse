resource "aws_s3_bucket" "my_bucket" {
  bucket = "my-bucket-test-asdfdadfsasdafs-afdab234423"
  tags = {
    Name = "my-bucket-us-eest-1"
  }
}

resource "aws_s3_bucket" "my_bucket_us_west_2" {
  bucket   = "my-bucket-test2-asdasdasdasda-afdab23442432432"
  provider = aws.us_west_2
  tags = {
    Name = "my-bucket-us-west-2"
  }
}