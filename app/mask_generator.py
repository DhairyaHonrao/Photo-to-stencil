
import cv2
import numpy as np
from mask_cleanup import remove_small_components

def generate_masks(label_map, centers, output_folder):
    """
    Generate and save one binary mask for each colour.
    """

    for i in range(len(centers)):

        # Create binary mask for this colour
        mask = np.where(
            label_map == i,
            255,
            0
        ).astype(np.uint8)

        mask = remove_small_components(
            mask,
            min_area=10
        )
        # Convert BGR colour to HEX
        b, g, r = [
            int(value) for value in centers[i]
        ]

        hex_color = f"{r:02X}{g:02X}{b:02X}"

        # Save mask
        mask_path = output_folder / f"mask_{hex_color}.png"

        cv2.imwrite(
            str(mask_path),
            mask,
            [cv2.IMWRITE_PNG_COMPRESSION, 0]
        )

        print(f"Saved mask: {mask_path.name}")
