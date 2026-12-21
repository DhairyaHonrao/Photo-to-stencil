
import cv2
import numpy as np


def quantize_colors(image, number_of_colors=6):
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

    print("\nClustering completed!")
    print("Number of colour clusters:", len(centers))

    # Convert cluster centres into 8-bit colour values
    centers = np.uint8(centers)

    # Count pixels belonging to each cluster
    pixel_counts = np.bincount(labels.flatten())

    print("\nDetected colour palette:")

    for i, color in enumerate(centers):
        print(
            f"Colour {i + 1}: "
            f"BGR {color}, "
            f"Pixels: {pixel_counts[i]}"
        )

    # Replace every pixel with its assigned cluster colour
    quantized_pixels = centers[labels.flatten()]

    # Reconstruct the original image dimensions
    quantized_image = quantized_pixels.reshape((height, width, 3))

    # Convert cluster labels back into image dimensions
    label_map = labels.reshape((height, width))

    return quantized_image, label_map, centers
