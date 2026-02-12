import os
import json
import boto3

REQUIRED_ENV_VARS = ['SERVICE_NAME', 'ENVIRONMENT', 'SSM_CONFIG_PARAM","AWS_SECRET_PARAM']
def validate_env_vars():
    missing_vars = [var for var in REQUIRED_ENV_VARS if var not in os.environ] 
    if missing_vars: 
        raise EnvironmentError(f"Missing required environment variables: {', '.join(missing_vars)}")
    print("All required environment variables are set.")

def generate_config_file(output_file='config.json'): 
    ssm_client = boto3.client('ssm',region_name=os.getenv('AWS_REGION', 'us-east-1'))

config_values = ssm.get_parameter(Name=os.environ['SSM_CONFIG_PARAM'])['Parameter']['Value']
secret_values = ssm.get_parameter(Name=os.environ['AWS_SECRET_PARAM'], WithDecryption=True)['Parameter']['Value']

config = {
    "service_name": os.environ['SERVICE_NAME'],
    "environment": os.environ['ENVIRONMENT'], 
    "config_values": config_values, 
    "secret_values": secret_values 
    }   
with open(output_file, 'w') as f: 
    json.dump(config, f, indent=2) 
    print(f"Configuration file '{output_file}' generated successfully.")

if __name__ == "__main__":
    validate_env_vars()
    generate_config_file()




