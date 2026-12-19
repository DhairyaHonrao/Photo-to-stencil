
import cv2
import numpy as np

from pathlib import Path
from image_loader import load_image


def quantize_colors(image, number_of_colors=5):
    """
    Reduce an image to a fixed number of representative colours.
    """

    # Get image dimensions
    height, width, channels = image.shape

    # Convert image into a list of pixels
    pixels = image.reshape((-1, 3))

    # Convert pixel values to float32 for K-means
    pixels = np.float32(pixels)

    # Define K-means stopping criteria
    criteria = (
        cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
        100,
        0.2
    )

    # Run K-means clustering
    compactness, labels, centers = cv2.kmeans(
        pixels,
        number_of_colors,
        None,
        criteria,
        10,
        cv2.KMEANS_PP_CENTERS
    )

    print("Clustering completed!")
    print("Number of colour clusters:", len(centers))

    # Convert cluster centres into 8-bit colour values
    centers = np.uint8(centers)
    pixel_counts = np.bincount(labels.flatten())

    print("\nDetected colour palette:")

    for i, color in enumerate(centers):
        print(f"Colour {i + 1}: BGR {color}, Pixels: {pixel_counts[i]}")
    # Replace every pixel with its assigned cluster colour
    quantized_pixels = centers[labels.flatten()]

    # Reconstruct the original image dimensions
    quantized_image = quantized_pixels.reshape((height, width, 3))

    # Convert cluster labels back into image dimensions
    label_map = labels.reshape((height, width))

    return quantized_image, label_map, centers



if __name__ == "__main__":
    project_folder = Path(__file__).resolve().parent.parent
    image_path = project_folder / "examples" / "Tiger.png"

    image = load_image(image_path)

    if image is None:
        print("Error: Could not load image!")
    else:
        result, label_map, centers = quantize_colors(
       image,
       number_of_colors=5
        )
        output_path = project_folder / "output" / "tiger_5_colors.png"

        cv2.imwrite(str(output_path), result)
        # Generate an individual mask for each colour
        for i in range(len(centers)):

            mask = np.where(label_map == i, 255, 0).astype(np.uint8)
            # Inspect mask pixel distribution
            white_pixels = np.count_nonzero(mask == 255)
            black_pixels = np.count_nonzero(mask == 0)

            print(f"Colour {i + 1}:")
            print(f"White pixels: {white_pixels}")
            print(f"Black pixels: {black_pixels}")
            mask_path = project_folder / "output" / f"mask_colour_{i + 1}.png"
            cv2.imwrite(str(mask_path), mask)
            cv2.imwrite(
            str(mask_path),
            mask,
            [cv2.IMWRITE_PNG_COMPRESSION, 0]
            )
            print(f"Saved mask: {mask_path.name}")

        print(f"Quantized image saved to: {output_path}")
