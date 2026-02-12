# FastAPI ECS Farget Service

## Architecture Overview

Client -> ALB -> ECS Farget (FASTAPI) -> CloudWatch logs
SSM Parameters for config/secret

## Deployment Steps

1. Build and Push Docker Image : Bash
  docker build -t ecr_repo:latest .
  docker push ecr_repo:latest

2. Terraform Deployment
    cd Terraform_Assignment_Virtusa/terraform
    terraform init
    terraform fmt
    terraform validate
    terraform plan
    terraform apply

3. Verify :
   curl http://<alb_dns>/health
   curl http://<alb_dns>   

4.  Destroy :
    terraform destroy

Security Considerations
  i. ECS task IAM role has least privilege to only read SSM params.
  ii. Secret Stored as securingString in SSm Parameter store.
  iii. ALB SG only allows 0.0.0.0/0 for demonstration; restrict in production.

Trade offs
  1. One task only, minimal HA for demo purpose
  2. Simplified Python helper without full error handling
  3. No CI/CD pipeline included due to time constraints.  

Improvements 
  1. Add autoscaling for ECS service
  2. integarte Prometheus for metrics
  3. Use terraform modules for resusabilities
  4. Better secret management (AWS secret Manager) and VPC private subnet deployment
    

