variable "github_token" {
  description = "GitHub Personal Access Token"
  type        = string
  sensitive   = true # Marks this variable as sensitive, preventing it from appearing in logs and console output
}

variable "repository_name" {
  description = "Name of the GitHub repository to create"
  type        = string
  default     = "mlops-lab11-repository"
}

variable "repository_description" {
  description = "Description of the GitHub repository"
  type        = string
  default     = "Repository created for mlops lab"
}

variable "repository_public" {
  description = "Whether the repository is public"
  type        = bool
  default     = true
}