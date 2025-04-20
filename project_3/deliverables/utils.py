from openai import AzureOpenAI
import os
import json
import base64
from mimetypes import guess_type
from dotenv import load_dotenv, find_dotenv


def create_openai_client(api_version, api_key, api_endpoint):
    client = AzureOpenAI(
        api_version=api_version,
        api_key=api_key,
        azure_endpoint=api_endpoint
    )
    return client

def get_azure_config():

    _ = load_dotenv(find_dotenv()) # read local .env file

    # Helper function to fetch environment variables with error handling
    def get_env_var(var_name, required=True):
        value = os.getenv(var_name)
        if not value and required:
            raise ValueError(f"Environment variable '{var_name}' is missing.")
        return value

    try:
        azure_config = {
            "GPT": {
                "API_KEY": get_env_var("AZURE_GPT_API_KEY"),
                "ENDPOINT": get_env_var("AZURE_GPT_ENDPOINT"),
                "DEPLOYMENT": get_env_var("GPT_DEPLOYMENT"),
                "VERSION": get_env_var("GPT_VERSION"),
            },
            "DALLE": {
                "API_KEY": get_env_var("AZURE_DALLE_API_KEY"),
                "ENDPOINT": get_env_var("AZURE_DALLE_ENDPOINT"),
                "DEPLOYMENT": get_env_var("DALLE_DEPLOYMENT"),
                "VERSION": get_env_var("DALLE_VERSION"),
            },
            "WHISPER": {
                "API_KEY": get_env_var("AZURE_WHISPER_API_KEY"),
                "ENDPOINT": get_env_var("AZURE_WHISPER_ENDPOINT"),
                "DEPLOYMENT": get_env_var("WHISPER_DEPLOYMENT"),
                "VERSION": get_env_var("WHISPER_VERSION"),
            },
        }
    except ValueError as e:
        # Log the error and re-raise it
        print(f"Error loading Azure configuration: {e}")
        raise

    return azure_config