# -*- coding: utf-8 -*-

import cv2
import numpy as np
import gradio as gr

def analyze_environment(image):
    """
    Analyze the environment in a given image, provide improvement suggestions, and enhance the image visually with colored dots and paths.
    """
    # Convert the image to OpenCV format
    image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

    # Convert to HSV for color segmentation
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define color range for green areas (grass/trees)
    lower_green = np.array([35, 50, 50])
    upper_green = np.array([90, 255, 255])
    mask_green = cv2.inRange(hsv, lower_green, upper_green)

    # Define color range for water areas (blue/grey tones)
    lower_water = np.array([75, 10, 10])
    upper_water = np.array([120, 100, 100])
    mask_water = cv2.inRange(hsv, lower_water, upper_water)

    # Calculate green and water percentages
    green_percentage = np.sum(mask_green > 0) / mask_green.size * 100
    water_percentage = np.sum(mask_water > 0) / mask_water.size * 100

    # Generate detailed suggestions
    suggestions = []
    if green_percentage < 20:
        suggestions.append(
            "🌱 Add More Greenery: The environment has insufficient green areas. "
            "Planting native trees, shrubs, and grass will help restore greenery, improve air quality, "
            "and support biodiversity."
        )
    elif 20 <= green_percentage < 50:
        suggestions.append(
            "🌳 Enhance Biodiversity: The green coverage is moderate, but adding flowering plants can attract pollinators like bees and butterflies, "
            "which are essential for maintaining a balanced ecosystem."
        )
    else:
        suggestions.append(
            "🌿 Maintain Green Spaces: The greenery is abundant and well-maintained. "
            "Consider introducing a variety of plant species, such as fruit trees or vertical gardens, to enhance diversity further."
        )

    if water_percentage < 5:
        suggestions.append(
            "💧 Introduce Water Features: A small pond or fountain can enhance biodiversity by providing a habitat for aquatic species. "
            "It also adds aesthetic and recreational value to the area."
        )
    elif 5 <= water_percentage < 30:
        suggestions.append(
            "🌊 Improve Water Quality: The water body is moderate in size. Regular monitoring of pollutants and adding aquatic plants like reeds "
            "or water lilies can help oxygenate the water and support aquatic life."
        )
    else:
        suggestions.append(
            "🦆 Support Aquatic Wildlife: The large water body is ideal for encouraging wildlife such as ducks and fish. "
            "Install floating plants and create designated feeding areas to support the ecosystem."
        )

    suggestions.append(
        "🛤️ Build Pathways: Adding walking paths can make the area more accessible and encourage community engagement. "
        "Use eco-friendly materials like gravel or wood for sustainability."
    )
    suggestions.append(
        "🗑️ Install Waste Bins: Placing waste bins strategically throughout the area will help reduce littering and maintain cleanliness. "
        "Consider using bins for recycling and general waste to promote eco-conscious behavior."
    )

    # Enhance the image with colored dots and paths
    improved_image = image.copy()
    height, width, _ = improved_image.shape

    # Add dots for suggestions
    cv2.circle(improved_image, (int(width * 0.8), int(height * 0.9)), 20, (0, 0, 255), -1)  # Red for bin
    cv2.circle(improved_image, (int(width * 0.3), int(height * 0.4)), 20, (0, 255, 0), -1)  # Green for tree
    cv2.circle(improved_image, (int(width * 0.6), int(height * 0.5)), 20, (255, 0, 0), -1)  # Blue for flowers

    # Add description text at the bottom
    text_color = (255, 255, 255)
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.7
    thickness = 2
    description = [
        "Red: Place a bin to reduce littering",
        "Green: Add a tree for shade and biodiversity",
        "Blue: Plant flowers to enhance aesthetics and attract pollinators",
    ]
    y_offset = int(height * 0.95)
    for i, desc in enumerate(description):
        cv2.putText(improved_image, desc, (20, y_offset + i * 30), font, font_scale, text_color, thickness, cv2.LINE_AA)

    # Return results and improved image
    results = (
        f"----- Environment Analysis -----\n"
        f"Green Area: {green_percentage:.2f}%\n"
        f"Water Area: {water_percentage:.2f}%\n\n"
        "----- Suggestions for Improvement -----\n" +
        "\n\n".join(suggestions)
    )
    improved_image = cv2.cvtColor(improved_image, cv2.COLOR_BGR2RGB)  # Convert back to RGB for display
    return results, improved_image

# Gradio interface
interface = gr.Interface(
    fn=analyze_environment,
    inputs=gr.Image(type="pil"),
    outputs=[gr.Textbox(label="Suggestions"), gr.Image(label="Improved Environment")],
    title="AI Ecosystem Checker with Visual Markers and Suggestions",
    description=(
        "Upload an image of an environment, and the AI will analyze it, provide detailed suggestions for improvement, "
        "and visually mark suggested areas on the image with colored dots."
    )
)

# Launch the app
interface.launch()