
from pathlib import Path

from image_loader import load_image


MAX_ARTWORK_SIZE_MM = 180


def get_positive_number(message):
    """Ask the user for a positive numerical value."""

    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter a number greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_unit():
    """Ask the user to select a unit of measurement."""

    units = {
        "1": ("mm", 1),
        "2": ("cm", 10),
        "3": ("in", 25.4)
    }

    while True:
        print("\nSelect unit of measurement:")
        print("1. Millimetres (mm)")
        print("2. Centimetres (cm)")
        print("3. Inches (in)")

        choice = input("Your choice: ").strip()

        if choice in units:
            return units[choice]

        print("Invalid choice. Please select 1, 2 or 3.")


def calculate_artwork_size(
    image_width,
    image_height,
    canvas_width_mm,
    canvas_height_mm
):
    """Calculate artwork dimensions while preserving aspect ratio."""

    scale = min(
        canvas_width_mm / image_width,
        canvas_height_mm / image_height,
        MAX_ARTWORK_SIZE_MM / max(image_width, image_height)
    )

    artwork_width_mm = image_width * scale
    artwork_height_mm = image_height * scale

    return artwork_width_mm, artwork_height_mm, scale


def main():

    print("\n===================================")
    print("       PHOTO TO STENCIL")
    print("===================================")

    # Get canvas dimensions
    canvas_width = get_positive_number("\nEnter canvas width: ")
    canvas_height = get_positive_number("Enter canvas height: ")

    # Get measurement unit
    unit_name, conversion_factor = get_unit()

    # Convert canvas dimensions into millimetres
    canvas_width_mm = canvas_width * conversion_factor
    canvas_height_mm = canvas_height * conversion_factor

    # Load the example image
    project_folder = Path(__file__).resolve().parent.parent
    image_path = project_folder / "examples" / "Tiger.png"

    image = load_image(image_path)

    if image is None:
        print("Error: Could not load image.")
        return

    image_height, image_width = image.shape[:2]

    # Calculate physical artwork dimensions
    artwork_width, artwork_height, scale = calculate_artwork_size(
        image_width,
        image_height,
        canvas_width_mm,
        canvas_height_mm
    )

    print("\n========== RESULTS ==========")
    print(f"Canvas: {canvas_width_mm:.2f} × {canvas_height_mm:.2f} mm")
    print(f"Original image: {image_width} × {image_height} pixels")
    print(f"Artwork size: {artwork_width:.2f} × {artwork_height:.2f} mm")
    print(f"Scale: {scale:.5f} mm per pixel")
    print("=============================")


if __name__ == "__main__":
    main()
