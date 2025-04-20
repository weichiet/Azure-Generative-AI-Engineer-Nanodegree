import openai
import requests
import os

def get_dalle_prompt(client, deployment_name, complaint_text):
    
    prompt = f"""Given the following customer complaint:

    {complaint_text}

    Please generate a detailed visual description for an image that accurately represents the complaint, focusing exclusively on the product and its defect. Your description should include the following details:
    - **Product & Defect:** Clearly illustrate the product mentioned in the complaint. Show the specific defect or malfunction described (e.g., a cracked smartphone screen, a malfunctioning blender, or a wobbly baby stroller).
    - **Context & Environment:** Depict the setting where the product is normally used. This could be a modern living room, a busy kitchen, a stylish boutique, or any location that best contextualizes the complaint.
    - **Additional Visual Cues:** Include any additional details or symbols that help communicate the issue (for example, digital glitch effects for a tech fault, smoke or overheating symbols for electronic issues, or visual discrepancies that suggest low quality).
    - **Stylistic Elements:** Optionally, suggest a style for the image (e.g., photorealistic, digital art, or a stylized illustration) to match the tone of the complaint.

    For example, if the complaint is about a smartphone with a defective screen and battery issues, the output prompt could be: 'A photorealistic image of a modern smartphone with a visibly cracked screen and digital glitch effects, placed on a cluttered desk in a dimly lit room.'

    Ensure that your final output exclusively focuses on the product and its defect without including any depiction of the customer."""

    response = client.chat.completions.create(
        model=deployment_name,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                ]
            }
        ],
        max_tokens=1024
    )
    return response.choices[0].message.content