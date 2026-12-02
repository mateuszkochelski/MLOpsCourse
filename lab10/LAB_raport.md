# Laboratory 10 – Terraform

## 1. GitHub Repository Creation

Terraform code: [`project/`](project/)

```bash
$ terraform apply

Plan: 1 to add, 0 to change, 0 to destroy.

Enter a value: yes

github_repository.example: Creating...
github_repository.example: Creation complete after 10s [id=terraform-managed-repo]

Apply complete! Resources: 1 added, 0 changed, 0 destroyed.

Outputs:

repository_url = "https://github.com/mateuszkochelski/terraform-managed-repo"
```

![GitHub repository created using Terraform](images/image.png)

## 2. Exercise 1 – GitHub Repository Refactoring

Terraform code: [`project/`](project/)

![GitHub repository after Terraform configuration refactoring](images/image-1.png)

## 3. Remote State Backend

Terraform code: [`project/`](project/)

### S3 Bucket Creation

```bash
$ AWS_REGION="eu-central-1"
$ AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)
$ BUCKET_NAME="terraform-state-${AWS_ACCOUNT_ID}-${AWS_REGION}"

$ aws s3api create-bucket \
    --bucket "$BUCKET_NAME" \
    --region "$AWS_REGION" \
    --create-bucket-configuration LocationConstraint="$AWS_REGION"

{
    "Location": "http://terraform-state-711387139653-eu-central-1.s3.amazonaws.com/",
    "BucketArn": "arn:aws:s3:::terraform-state-711387139653-eu-central-1"
}

$ aws s3api put-public-access-block \
    --bucket "$BUCKET_NAME" \
    --public-access-block-configuration \
    BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

$ aws s3api put-bucket-versioning \
    --bucket "$BUCKET_NAME" \
    --versioning-configuration Status=Enabled

$ aws s3api put-bucket-encryption \
    --bucket "$BUCKET_NAME" \
    --server-side-encryption-configuration \
    '{"Rules":[{"ApplyServerSideEncryptionByDefault":{"SSEAlgorithm":"AES256"}}]}'
```

### Terraform Deployment

```bash
$ terraform init

Initializing the backend...
Initializing provider plugins...

- Finding hashicorp/aws versions matching "~> 5.0"...
- Reusing previous version of integrations/github from the dependency lock file
- Installing hashicorp/aws v5.100.0...
- Installed hashicorp/aws v5.100.0 (signed by HashiCorp)
- Using previously-installed integrations/github v5.45.0

Terraform has been successfully initialized!

$ terraform apply

Plan: 2 to add, 0 to change, 0 to destroy.

Enter a value: yes

aws_ecr_repository.foo: Creating...
github_repository.example: Creating...
aws_ecr_repository.foo: Creation complete after 1s [id=bar]
github_repository.example: Creation complete after 10s [id=terraform-managed-repo]

Apply complete! Resources: 2 added, 0 changed, 0 destroyed.

Outputs:

repository_url = "https://github.com/mateuszkochelski/terraform-managed-repo"
```

![S3 remote state backend](images/image-2.png)

## 4. AWS Provider Aliases

Terraform code: [`aliases/`](aliases/)

```bash
$ terraform apply

Plan: 2 to add, 0 to change, 0 to destroy.

Enter a value: yes

aws_s3_bucket.my_bucket: Creating...
aws_s3_bucket.my_bucket_us_west_2: Creating...

aws_s3_bucket.my_bucket: Creation complete after 4s [id=my-bucket-test-asdfdadfsasdafs-afdab234423]
aws_s3_bucket.my_bucket_us_west_2: Creation complete after 5s [id=my-bucket-test2-asdasdasdasda-afdab23442432432]

Apply complete! Resources: 2 added, 0 changed, 0 destroyed.
```

![S3 buckets created in multiple AWS regions using provider aliases](images/image-3.png)

## 5. Exercise 2 – Multi-Region S3 Deployment

Terraform code: [`exercise2/`](exercise2/)

```bash
$ terraform apply

Plan: 8 to add, 0 to change, 0 to destroy.

Enter a value: yes

random_id.bucket_suffix[0]: Creating...
random_id.bucket_suffix[1]: Creating...

random_id.bucket_suffix[1]: Creation complete after 0s [id=tj-sRXDwLIVraQ]
random_id.bucket_suffix[0]: Creation complete after 0s [id=UKK7cVowU3EjMA]

aws_s3_bucket.s3_us_east_1: Creating...
aws_s3_bucket.s3_us_west_2: Creating...

aws_s3_bucket.s3_us_east_1: Creation complete after 3s [id=exercise-2-bucket-us-east-1-50a2bb715a3053712330]
aws_s3_bucket.s3_us_west_2: Creation complete after 5s [id=exercise-2-bucket-us-west-2-b63fac4570f02c856b69]

aws_s3_bucket_versioning.s3_us_east_1: Creation complete after 2s [id=exercise-2-bucket-us-east-1-50a2bb715a3053712330]
aws_s3_bucket_versioning.s3_us_west_2: Creation complete after 2s [id=exercise-2-bucket-us-west-2-b63fac4570f02c856b69]

aws_s3_bucket_lifecycle_configuration.s3_us_east_1: Creation complete after 58s [id=exercise-2-bucket-us-east-1-50a2bb715a3053712330]
aws_s3_bucket_lifecycle_configuration.s3_us_west_2: Creation complete after 58s [id=exercise-2-bucket-us-west-2-b63fac4570f02c856b69]

Apply complete! Resources: 8 added, 0 changed, 0 destroyed.

Outputs:

bucket_arns = {
  "us-east-1" = "arn:aws:s3:::exercise-2-bucket-us-east-1-50a2bb715a3053712330"
  "us-west-2" = "arn:aws:s3:::exercise-2-bucket-us-west-2-b63fac4570f02c856b69"
}

bucket_regions = {
  "exercise-2-bucket-us-east-1-50a2bb715a3053712330" = "us-east-1"
  "exercise-2-bucket-us-west-2-b63fac4570f02c856b69" = "us-west-2"
}
```

![Multi-region S3 buckets created using Terraform](images/image-4.png)

## 6. Exercise 3 – Terraform Modules

Terraform code: [`exercise3/`](exercise3/)

```bash
$ terraform apply

Plan: 8 to add, 0 to change, 0 to destroy.

Enter a value: yes

random_id.bucket_suffix[1]: Creating...
random_id.bucket_suffix[0]: Creating...

random_id.bucket_suffix[0]: Creation complete after 0s [id=HJBkAgIJ]
random_id.bucket_suffix[1]: Creation complete after 0s [id=TlKj5CvJ]

module.s3_us_east_1.aws_s3_bucket.this: Creating...
module.s3_us_west_2.aws_s3_bucket.this: Creating...

module.s3_us_east_1.aws_s3_bucket.this: Creation complete after 3s [id=multi-region-bucket-us-east-1-1c9064020209]
module.s3_us_west_2.aws_s3_bucket.this: Creation complete after 4s [id=multi-region-bucket-us-west-2-4e52a3e42bc9]

module.s3_us_east_1.aws_s3_bucket_versioning.this: Creation complete after 2s [id=multi-region-bucket-us-east-1-1c9064020209]
module.s3_us_west_2.aws_s3_bucket_versioning.this: Creation complete after 2s [id=multi-region-bucket-us-west-2-4e52a3e42bc9]

module.s3_us_east_1.aws_s3_bucket_lifecycle_configuration.this: Creation complete after 58s [id=multi-region-bucket-us-east-1-1c9064020209]
module.s3_us_west_2.aws_s3_bucket_lifecycle_configuration.this: Creation complete after 59s [id=multi-region-bucket-us-west-2-4e52a3e42bc9]

Apply complete! Resources: 8 added, 0 changed, 0 destroyed.

Outputs:

bucket_arns = {
  "us-east-1" = "arn:aws:s3:::multi-region-bucket-us-east-1-1c9064020209"
  "us-west-2" = "arn:aws:s3:::multi-region-bucket-us-west-2-4e52a3e42bc9"
}

bucket_regions = {
  "multi-region-bucket-us-east-1-1c9064020209" = "us-east-1"
  "multi-region-bucket-us-west-2-4e52a3e42bc9" = "us-west-2"
}
```

![Multi-region S3 buckets deployed using Terraform modules](images/image-5.png)