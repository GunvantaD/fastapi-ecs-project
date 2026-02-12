resource "aws_ssm_parameter" "config_param" {

  name        = var.ssm_config_param
  description = "Configuration parameter for my application"
  type        = "String"
  value       = "example-config-value"
}

resource "aws_ssm_parameter" "secret_param" {
  name        = var.ssm_secret_param
  description = "Secret parameter for my application"
  type        = "SecureString"
  value       = "example-secret-value"
}