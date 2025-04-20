import gradio as gr
import json
import os
from whisper import transcribe_audio
from dalle import generate_image
from vision import describe_image
from gpt import classify_with_gpt
from get_dalle_prompt import get_dalle_prompt
from image_annotation import annotate_image
from utils import get_azure_config, create_openai_client

def process_complaint(audio_file_path, annotation_info_text):
    """
    Orchestrates the workflow for handling customer complaints.
    
    Inputs:
      - audio_file_path: Path to the uploaded customer complaint audio.
      - annotation_info_text: A JSON string with annotation info (bounding box coordinates)
        in the following format:
        {
            "description": "<narrative description>",
            "annotations": [
                {
                  "label": "Cracked Screen",
                  "bounding_box": { "x": 120, "y": 200, "width": 180, "height": 120 }
                },
                ...
            ]
        }
        If this input is left empty, the annotation step will be skipped.
    
    Returns:
      - Transcribed text (string)
      - Generated image path (string, which Gradio will load as an image)
      - Annotated image path (string, or same as generated image if no annotation info provided)
      - Image description (string)
      - Classification result (JSON object)
    """
    # Temporary identifier for output file names
    idx = "temp"
    transcription_path = f'output/transcription/customer_complaint_{idx}.txt'
    generated_image_path = f'output/images/customer_complaint_{idx}.png'
    image_description_path = f'output/description/customer_complaint_image description{idx}.txt'
    annotation_info_path = f'output/annotation/customer_complaint_annotation_info_{idx}.json'
    annotated_image_path = f"output/images/annotated_customer_complaint_{idx}.png"
    classification_path = f'output/classification/customer_complaint_classification_{idx}.json'

    
    # Ensure necessary output directories exist
    os.makedirs(os.path.dirname(transcription_path), exist_ok=True)
    os.makedirs(os.path.dirname(generated_image_path), exist_ok=True)
    os.makedirs(os.path.dirname(image_description_path), exist_ok=True)
    os.makedirs(os.path.dirname(annotation_info_path), exist_ok=True)
    os.makedirs(os.path.dirname(annotated_image_path), exist_ok=True)
    os.makedirs(os.path.dirname(classification_path), exist_ok=True)

    # Load Azure configuration and create OpenAI clients.
    azure_config = get_azure_config()
    whisper_client = create_openai_client(
        azure_config['WHISPER']['VERSION'], 
        azure_config['WHISPER']['API_KEY'], 
        azure_config['WHISPER']['ENDPOINT']
    )
    gpt4v_client = create_openai_client(
        azure_config['GPT']['VERSION'], 
        azure_config['GPT']['API_KEY'], 
        azure_config['GPT']['ENDPOINT']
    )
    dalle_client = create_openai_client(
        azure_config['DALLE']['VERSION'], 
        azure_config['DALLE']['API_KEY'], 
        azure_config['DALLE']['ENDPOINT']
    )

    # 1. Transcribe the audio complaint.
    complaint_text = transcribe_audio(whisper_client, azure_config['WHISPER']['DEPLOYMENT'], audio_file_path)
    with open(transcription_path, 'w') as transcription_file:
        transcription_file.write(complaint_text)
    print("\nTranscribed Text: ", complaint_text)

    # 2. Create a prompt from the transcription.
    image_prompt = get_dalle_prompt(gpt4v_client, azure_config['GPT']['DEPLOYMENT'], complaint_text)
    print("\nDALL-E Prompt: ", image_prompt)

    # 3. Generate an image based on the prompt.
    generate_image(dalle_client, azure_config['DALLE']['DEPLOYMENT'], image_prompt, generated_image_path)
    
    # 4. Describe the generated image.
    image_description = describe_image(gpt4v_client, azure_config['GPT']['DEPLOYMENT'], generated_image_path)
    with open(image_description_path, 'w') as image_desc_file:
        image_desc_file.write(image_description)
    print(f"\nImage Description:\n {image_description}")

    # 6. Classify the complaint based on the image description.
    classification = classify_with_gpt(gpt4v_client, azure_config['GPT']['DEPLOYMENT'], image_description)
    classification_data = json.loads(classification.strip('```json\n').strip('```'))
    with open(classification_path, 'w') as class_file:
        json.dump(classification_data, class_file, indent=4)
    print("\nClassification Response:")
    print(classification_data)

    # Return the outputs.
    return complaint_text, generated_image_path, image_description, classification_data

# Create a Gradio interface with two inputs: an audio file and an optional annotation info JSON.
iface = gr.Interface(
    fn=process_complaint,
    inputs=[
        gr.Audio(type="filepath", label="Upload Customer Complaint Audio"),
    ],
    outputs=[
        gr.Textbox(label="Transcribed Text"),
        gr.Image(label="Generated Image"),
        gr.Markdown(label="Image Description"),
        gr.JSON(label="Classification Result")
    ],
    title="Customer Complaint Classifier and Annotator",
    description=(
        "Upload an audio file containing a customer complaint about a product defect. "
        "The app will transcribe the audio, generate an image representing the complaint, "
        "describe the image, and classify the complaint into a product category/subcategory."
    ),
    flagging_options=[]
)

if __name__ == "__main__":
    iface.launch()
