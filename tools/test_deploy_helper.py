import os
from deploy_helper import validate_env_vars, generate_config_file

def test_generate_config():
    os.environ.update({
        'SERVICE_NAME': 'fastapi-service', 
        'ENVIRONMENT': 'dev', 
        'SSM_CONFIG_PARAM': '/fastapi/config', 
        'AWS_SECRET_PARAM': '/fastapi/secret',
        'AWS_REGION': 'us-east-1'

    })

validate_env_vars()
generate_config_file('test_config.json')
with open('test_config.json')as f: data = f.read()
assert "service_name" in data
assert "config_values" in data

test_generate_config()
print("All tests passed successfully.")
