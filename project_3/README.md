# 🎧 Customer Complaint Classification with Generative AI

## 🧩 Project Overview

Imagine you're part of the customer experience team at a major e-commerce company. Every day, hundreds of customer complaints pour in—some as voice messages, others as written emails. Manually sorting and categorizing these complaints is time-consuming and prone to human error.

This project introduces a fully automated, AI-powered pipeline designed to transcribe, visualize, and classify customer complaints to enhance support workflows and accelerate issue resolution.

<div align="center">
    <img src="./project-overview.jpeg" alt="Project Overview" width="600"/>
</div>

---

## 💡 Project Goal

To build an **end-to-end AI solution** that transforms raw customer complaint audio into actionable insights using state-of-the-art generative AI tools.

---

## 🛠️ Key Features & Capabilities

- 🔊 **Audio Transcription** using OpenAI's Whisper to convert voice complaints to text
- 🎨 **Image Generation** with DALL·E to visualize complaint scenarios
- 📝 **Image Description** via Vision models for better context understanding
- 🖍️ **Image Annotation** to highlight key problem areas
- 🗂️ **Complaint Classification** using GPT to categorize complaints into predefined categories and subcategories

---

## 🔧 Technologies Used

- **OpenAI Whisper** – Speech-to-text transcription
- **DALL·E** – Visual generation from text
- **Azure Vision API / GPT** – Image understanding & complaint categorization
- **Python** – Core orchestration and modular implementation

---

## 📂 Project Structure

```
deliverables/
│
├── main.py              # Orchestrates the full AI pipeline
├── utils.py             # Reusable functions
├── whisper.py           # Transcribes audio to text
├── get_dalle_prompt.py  # Generates prompts for DALL·E
├── dalle.py             # Generates images from transcribed text
├── vision.py            # Describes and annotates images
├── image_annotation.py  # Annotate the image
├── gpt.py               # Classifies complaints into categories
├── categories.json      # Metadata for classification structure
├── audio/               # Folder for input audio complaints
└── output/              # Folder for generated outputs
```

---

## 🚀 How It Works

You can run this project in **two ways**—either from the command line or through an interactive Gradio web app.

### 1. 🧪 CLI Workflow

For direct testing and full pipeline control:

```bash
python main.py
```

This will run the entire workflow from audio transcription to image generation and complaint classification. Output files will be saved to the `output/` directory.

### 2. 💻 Gradio App (Recommended for Demos)

For a user-friendly, interactive experience:

```bash
python main_gradio.py
```

This launches a web interface built with [Gradio](https://www.gradio.app/), where you can upload audio files and see the results instantly—no coding required.

📸 **Gradio App Preview:**

![Gradio App Screenshot](./deliverables/gradio_app_screenshot.png)

> _Screenshot shows the Gradio UI with fields for uploading audio, displaying transcription, generated image, image description, and classification result._


**Output Results**  
   Outputs are saved in the subfolders in `output/` directory:
   - `/transcription`
   - `/images`
   - `/descriptions`
   - `/annotations`
   - `/classification`
