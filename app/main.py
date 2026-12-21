import cv2
from pathlib import Path

from image_loader import load_image
from color_quantizer import quantize_colors
from mask_generator import generate_masks
from silhouette_generator import create_silhouette


if __name__ == "__main__":

    # Locate project folder
    project_folder = Path(__file__).resolve().parent.parent

    # Ask user for input image filename
    image_name = input(
        "Enter image filename (with extension): "
    ).strip()

    image_path = project_folder / "examples" / image_name

    # Load image
    image = load_image(image_path)

    if image is None:
        print(f"Error: Could not load image: {image_path}")

    else:

        # Create output folder using image filename
        output_folder = (
            project_folder / "output" / image_path.stem
        )

        output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        # Run K-means colour quantisation
        result, label_map, centers = quantize_colors(
            image,
            number_of_colors=6
        )

        # Save quantised image
        output_path = (
            output_folder /
            f"{image_path.stem}_6_colors.png"
        )

        cv2.imwrite(str(output_path), result)

        # Generate individual masks for each colour
        generate_masks(label_map, centers, output_folder)

        # Generate silhouette
        create_silhouette(output_folder, centers)

        print("\nQuantisation completed successfully!")
        print(f"Output folder: {output_folder}")
        print(f"Quantised image: {output_path.name}")