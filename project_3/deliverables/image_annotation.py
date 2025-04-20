from PIL import Image, ImageDraw, ImageFont
import json

def annotate_image(image_path, annotation_info_path, annotated_image_path):
    """
    Draw bounding boxes and labels on the original image based on provided annotations, and save it.

    Parameters:
        image_path (str): Path to the original image.
        annotations (dict): Dictionary containing annotation details in the following structure:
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
        annotated_image_path (str): Path to save the annotated image.
    """
    # Load the annotation information from the JSON file
    with open(annotation_info_path, 'r') as f:
        annotation = json.load(f)

    # Open the original image
    image = Image.open(image_path)
    draw = ImageDraw.Draw(image)

    # Choose a color and thickness for the bounding boxes
    box_color = "red"
    thickness = 3
    font_size = 20

    # Try to load a default font; if not available, fall back to the system default.
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except IOError:
        font = ImageFont.load_default()

    # Iterate through each annotation and draw its bounding box and label
    # for ann in annotations:
    # label = ann.get("label", "N/A")
    bbox = annotation.get("bounding_box", {})
    x = bbox.get("x", 0)
    y = bbox.get("y", 0)
    width = bbox.get("width", 0)
    height = bbox.get("height", 0)

    # Define the rectangle coordinates: (left, top, right, bottom)
    rect_coords = [x, y, x + width, y + height]
    
    # Draw multiple rectangles to simulate thickness
    for i in range(thickness):
        draw.rectangle(
            [rect_coords[0] - i, rect_coords[1] - i, rect_coords[2] + i, rect_coords[3] + i],
            outline=box_color
        )
    
        # # Draw the label text above the bounding box, if there is space
        # text_position = (x, max(y - font_size, 0))
        # draw.text(text_position, label, fill=box_color, font=font)
    
    # Save the annotated image to the specified path
    image.save(annotated_image_path)
    print(f"\nAnnotated image saved to {annotated_image_path}")