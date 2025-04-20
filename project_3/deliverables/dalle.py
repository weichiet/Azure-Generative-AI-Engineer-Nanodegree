# dalle.py

import openai
import requests
import os
import json

# Function to generate an image representing the customer complaint

def generate_image(client, deployment_name, image_prompt, image_path, image_size='1024x1024'):
    """
    Generates an image based on a prompt using OpenAI's DALL-E model.

    Returns:
    str: The path to the generated image.
    """
    # Call the DALL-E model to generate an image based on the prompt.
    print(f"\nGenerating image with prompt...")
    result = client.images.generate(
        model=deployment_name,
        prompt=image_prompt,
        size=image_size,
        quality='hd'
    )
    
    #Download the generated image and save it locally.
    json_response = json.loads(result.model_dump_json())
    image_url = json_response["data"][0]["url"]  # extract image URL from response
    print(f"\nGenerated Image URL: {image_url}")

    print(f"\nDownloading image to {image_path}...")
    generated_image = requests.get(image_url).content  # download the image
    with open(image_path, "wb") as image_file:
        image_file.write(generated_image)
    print(f"\nImage saved to {image_path}")

    return

# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     image_path = generate_image()
#     print(f"Generated image saved at: {image_path}")
