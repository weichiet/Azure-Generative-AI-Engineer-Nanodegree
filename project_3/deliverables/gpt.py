# gpt.py

import openai
import json

# Function to classify the customer complaint based on the image description
def classify_with_gpt(client, deployment_name, image_description):
    """
    Classifies the customer complaint into a category/subcategory based on the image description.

    Returns:
    str: The category and subcategory of the complaint.
    """

    # load a json file and dump as text
    with open('categories.json', 'r') as file:
        data = json.load(file)  # Load JSON content from the file
        product_categories = json.dumps(data)  # Convert the JSON object to a string
   
    # Create a prompt that includes the image description and other relevant details.
    prompt = f"""
    Using the provided product categories (in JSON format) and the detailed image description of the customer complaint, please perform the following tasks:

    1. **Category & Subcategory Classification:**  
    Analyze the image description and determine the most appropriate product category and subcategory that best match the issue. The product categories JSON includes entries such as 'Electronics,' 'Home & Kitchen,' 'Fashion,' etc., with their respective subcategories.  
    
    2. **Severity Level Assessment:**  
    Evaluate the extent of the issue described in the image. Assign a severity level to the complaint using one of the following options:  
    - **Low:** Minor issues that cause inconvenience but do not pose a significant risk.  
    - **Medium:** Noticeable problems that negatively impact functionality or quality.  
    - **High:** Critical defects that affect safety, performance, or user experience significantly.

    3. **Explanation:**  
    Include a brief explanation of your reasoning behind the chosen category/subcategory and the severity level.

    **Input:**
    - The product categories in JSON format.
    {product_categories}

    - The generated image description of the customer complaint.
    {image_description}

    **Output Example in JSONFormat:**

    "Category": [Selected Category]  
    "Subcategory": [Selected Subcategory]  
    "Severity Level": [Low/Medium/High]  
    "Explanation": [A brief explanation of why this classification and severity level were chosen.]
    
    Please provide the final classification based on the above criteria."""

    # Print the prompt for debugging purposes.
    print("\nPrompt for GPT Classification: ", prompt)

    # Call the GPT model to classify the complaint based on the prompt.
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
        response_format={ "type": "json_object" },
        max_tokens=1024
    )

    classification = response.choices[0].message.content
    # Return the classification result.
    return classification

# Example Usage (for testing purposes, remove/comment when deploying):
# if __name__ == "__main__":
#     classification = classify_with_gpt()
#     print(classification)
