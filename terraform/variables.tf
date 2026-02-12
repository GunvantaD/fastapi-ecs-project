variable "aws_region" {
  description = "The AWS region to deploy resources in"
  type        = string
  default     = "us-east-1"

}

variable "vpc_id" {

}

variable "subnet_ids" {
  type = list(string)
}

variable "service_name" {
  description = "The name of the ECS service"
  type        = string
  default     = "fastapi-service"
}

variable "container_image" {
}

variable "ssm_config_param" {
  default = "/fastapi/config"
}

variable "ssm_secret_param" {
  default = "/fastapi/secret"
}
