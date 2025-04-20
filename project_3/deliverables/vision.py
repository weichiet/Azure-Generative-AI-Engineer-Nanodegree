# vision.py

import openai
from mimetypes import guess_type
import base64

def local_image_to_data_url(image_path):
    mime_type, _ = guess_type(image_path)
    if mime_type is None:
        mime_type = 'application/octet-stream'

    with open(image_path, "rb") as image_file:
        base64_encoded_data = base64.b64encode(
            image_file.read()).decode('utf-8')
    return f"data:{mime_type};base64,{base64_encoded_data}"


# Function to describe the generated image and annotate issues
def describe_image(client, deployment_name, image_path,image_size='1024x1024'):
    """
    Describes an image and identifies key visual elements related to the customer complaint.

    Returns:
    str: A description of the image, including the annotated details.
    """
    #Load the generated image.
    data_url = local_image_to_data_url(image_path)

    # Define the prompt for the model
    # This prompt is designed to elicit a detailed description of the image content.
    prompt = """
    "Analyze the attached image and provide a detailed description of its content. Your description should include the following:

    1. **Product Identification:**  
    Identify the primary product visible in the image. Clearly describe its appearance, brand (if visible), and any notable features.

    2. **Defect and Issue Annotation:**  
    Highlight any specific defects, damage, or abnormalities that relate to the customer complaint. For instance, if there is a cracked screen, a malfunctioning button, or any indication of wear and tear, describe these details explicitly.  
    - Annotate specific objects or areas showing issues (e.g., "cracked screen area," "burn marks on the product," "loose components").
    
    3. **Additional Relevant Details:**  
    Include any other visible elements (symbols, text, markings) that could help clarify the nature of the problem or add context to the complaint.

    Example output:  
    'A photorealistic image depicting a modern smartphone on a cluttered desk in a dimly-lit room. The smartphone shows a visibly cracked screen with highlighted damage along the edges. There are digital overlay annotations pointing to the area of the damage, and subtle signs of overheating such as a warm color glow surrounding the device.'

    """
    print(f"\nDescribing image prompt: {prompt}")
    
    
    # Call the model to describe the image and identify key elements.
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": data_url}}
                ]
            }
        ],
        max_tokens=1024
    )

    # Extract and return the description from the model's response.
    image_description = response.choices[0].message.content    
    return image_description


# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     description = describe_image()
#     print(description)
