# whisper.py

import openai

# Function to transcribe customer audio complaints using the Whisper model


def transcribe_audio(client, deployment_name, audio_file_path):
    """
    Transcribes an audio file into text using OpenAI's Whisper model.

    Parameters:
    audio_file_path (str): The file path to the audio complaint. 

    Returns:
    str: The transcribed text of the audio file.
    """
    print(f"Transcribing audio file: {audio_file_path}")
    try:
        with open(audio_file_path, "rb") as audio_file:
            # Call the OpenAI Whisper model with the 'whisper-1' endpoint.
            transcript = client.audio.transcriptions.create(file=audio_file,model=deployment_name)
        # Return the transcribed text.
        return transcript.text
    except Exception as e:
        print(f"Error transcribing audio: {e}")
        return ""

# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     transcription = transcribe_audio()
#     print(transcription)
