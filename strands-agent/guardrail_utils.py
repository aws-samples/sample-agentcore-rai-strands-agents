"""
Simple utility to get guardrail configuration from AWS Parameter Store
"""
import boto3
import os
from functools import lru_cache

@lru_cache(maxsize=1)
def get_guardrail_id():
    """Get guardrail ID from Parameter Store (cached)"""
    ssm = boto3.client('ssm', region_name=os.getenv('AWS_DEFAULT_REGION', 'us-west-2'))
    response = ssm.get_parameter(Name='/strands-agent/guardrail-id')
    return response['Parameter']['Value']

@lru_cache(maxsize=1) 
def get_guardrail_version_arn():
    """Get versioned guardrail ARN from Parameter Store (cached)"""
    ssm = boto3.client('ssm', region_name=os.getenv('AWS_DEFAULT_REGION', 'us-west-2'))
    response = ssm.get_parameter(Name='/strands-agent/guardrail-version-arn')
    return response['Parameter']['Value']
