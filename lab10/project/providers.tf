terraform {
  required_version = ">=1.7.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
    github = {
      source  = "integrations/github"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    region       = "eu-central-1"
    bucket       = "terraform-state-711387139653-eu-central-1"
    key          = "lab10/remote-state/terraform.tfstate"
    use_lockfile = true
  }
}

provider "github" {
  token = var.github_token
}

provider "aws" {
  region = "eu-central-1"
}
