# main.py

# Import functions from other modules
import json
import os
from whisper import transcribe_audio
from dalle import generate_image
from vision import describe_image
from gpt import classify_with_gpt
from get_dalle_prompt import get_dalle_prompt
from image_annotation import annotate_image
from utils import get_azure_config, create_openai_client

# Define file paths for the audio complaint, image, and classification result
idx = "04"
audio_file_path = f'audio/customer_complaint_{idx}.mp3'
transcription_path = f'output/transcription/customer_complaint_{idx}.txt'
generated_image_path = f'output/images/customer_complaint_{idx}.png'
image_description_path = f'output/description/customer_complaint_image description{idx}.txt'
annotation_info_path = f'output/annotation/customer_complaint_annotation_info_{idx}.json'
annotated_image_path = f"output/images/annotated_customer_complaint_{idx}.png"
classification_path = f'output/classification/customer_complaint_classification_{idx}.json'

# Main function to orchestrate the workflow
def main():
    """
    Orchestrates the workflow for handling customer complaints.
    
    Steps include:
    1. Transcribe the audio complaint.
    2. Create a prompt from the transcription.
    3. Generate an image representing the issue.
    4. Describe the generated image.
    5. Annotate the reported issue in the image.
    6. Classify the complaint into a category/subcategory pair.
    
    Returns:
    None
    """

    # Load Azure configuration and create OpenAI clients
    azure_config = get_azure_config()
    whisper_client = create_openai_client(azure_config['WHISPER']['VERSION'], azure_config['WHISPER']['API_KEY'], azure_config['WHISPER']['ENDPOINT'])
    gpt4v_client = create_openai_client(azure_config['GPT']['VERSION'], azure_config['GPT']['API_KEY'], azure_config['GPT']['ENDPOINT'])
    dalle_client = create_openai_client(azure_config['DALLE']['VERSION'], azure_config['DALLE']['API_KEY'], azure_config['DALLE']['ENDPOINT'])

    # Transcribe the audio complaint
    complaint_text = transcribe_audio(whisper_client, azure_config['WHISPER']['DEPLOYMENT'], audio_file_path)
    #Save the transcription to a text file
    with open(transcription_path, 'w') as transcription_file:
        transcription_file.write(complaint_text)
        print(f"\nTranscription saved to {transcription_path}")
    print("\nTranscribed Text: ", complaint_text)

    # Create a prompt from the transcription.
    image_prompt = get_dalle_prompt(gpt4v_client, azure_config['GPT']['DEPLOYMENT'], complaint_text)
    print("\nDALL-E Prompt: ", image_prompt)

    # Generate an image based on the prompt.
    generate_image(dalle_client, azure_config['DALLE']['DEPLOYMENT'], image_prompt, generated_image_path)
    
    #Describe the generated image.
    image_description = describe_image(gpt4v_client, azure_config['GPT']['DEPLOYMENT'], generated_image_path)
    # Save the image description to a text file.
    with open(image_description_path, 'w') as image_description_file:
        image_description_file.write(image_description)
        print(f"\nImage description saved to {image_description_path}")
    print(f"\nImage description:\n {image_description}")

    # Create annotation_info_path if not exist
    if not os.path.exists(annotation_info_path):
        with open(annotation_info_path, 'w') as annotation_info_file:
            annotation_info_file.write(json.dumps({"description": image_description, 
                                                   "bounding_box":  { "x": None, "y": None, "width": None, "height": None }}, indent=4))

    print(f"\nThe image description has been generated.\nPlease define the the bounding box coordinates for the image description in the {annotation_info_path} file.\n")
    print("Once the bounding box coordinates are defined, please type Yes or Y to continue.\n")
    user_input = input("Continue? (Yes/Y to continue): ").strip().lower()

    while user_input not in ['yes', 'y']:
        print(f"Please define the bounding box coordinates in the {annotation_info_path} file.")
        user_input = input("Continue? (Yes/Y to continue): ").strip().lower()
    print("Continuing...\n")

    # Annotate the image with the reported issue
    try:
        annotate_image(generated_image_path, annotation_info_path, annotated_image_path)
    except Exception as e:
        print(f"Error during image annotation: {e}")
        
    # Classify the complaint based on the image description.
    classification = classify_with_gpt(gpt4v_client, azure_config['GPT']['DEPLOYMENT'], image_description)
    print("\nClassification Response:")
    classification_data = json.loads(classification.strip('```json\n').strip('```'))
    print(classification_data)

    # Save the classification result to a JSON file.
    with open(classification_path, 'w') as classification_file:
        json.dump(classification_data, classification_file, indent=4)
        print(f"\nClassification saved to {classification_path}") 

# Example Usage (for testing purposes, remove/comment when deploying):
if __name__ == "__main__":
    main()
