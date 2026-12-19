
from pathlib import Path
import cv2


def load_image(image_path):
    """
    Load an image from the given path.

    Returns:
        image: OpenCV image (BGR format), or None if loading fails.
    """
    image = cv2.imread(str(image_path))
    return image


if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent.parent
    image_path = project_folder / "examples" / "Tiger.png"

    image = load_image(image_path)

    if image is None:
        print("Error: Could not load image!")
    else:
        print("Image loaded successfully!")
        print(f"Image dimensions: {image.shape}")
