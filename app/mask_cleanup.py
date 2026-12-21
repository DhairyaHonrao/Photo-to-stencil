
import cv2


def remove_small_components(mask, min_area=10):
    """
    Remove small isolated white components from a binary mask.
    """

    number_of_labels, labels, stats, centroids = (
        cv2.connectedComponentsWithStats(
            mask,
            connectivity=8
        )
    )

    removed_count = 0

    # Label 0 is the black background
    for label in range(1, number_of_labels):

        area = stats[label, cv2.CC_STAT_AREA]

        if area < min_area:
            mask[labels == label] = 0
            removed_count += 1

    print(f"Small components removed: {removed_count}")

    return mask
