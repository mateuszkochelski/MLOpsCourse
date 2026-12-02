# AWS MLOps Lab – Text Embeddings Inference

## 1. IAM Configuration

### Administrative IAM User

![IAM user with AdministratorAccess policy](images/image.png)

## 2. Elastic Container Registry (ECR)

### Docker Image Repository

![ECR repository with the latest TEI image](images/image-1.png)

## 3. Virtual Private Cloud (VPC)

### VPC Architecture

![VPC resource map with subnets, Internet Gateway and NAT Gateway](images/image-2.png)

### Public Route Table

![Public route table routing configuration](images/image-3.png)

![Public route table subnet associations](images/image-4.png)

### Private Route Table

![Private route table routing configuration](images/image-5.png)

![Private route table subnet associations](images/image-6.png)

## 4. ECS and Fargate Deployment

### Target Group Health

![Target group with two healthy targets](images/image-7.png)

### Running ECS Tasks

![ECS cluster with two running Fargate tasks](images/image-8.png)

## 5. Embedding Service Testing

### API Testing

![Python script for testing the embedding service and calculating cosine similarity](images/image-9.png)

### Python Test and Cosine Similarity

![Python test results with cosine similarity scores](images/image-10.png)

## 6. Cleanup

### Proof of Resource Cleanup

![ECS cluster after service and task removal](images/image-11.png)
