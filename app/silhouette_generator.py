
import cv2


def create_silhouette(output_folder, centers):
    """
    Ask the user to select the background colour
    and generate the silhouette mask.
    """

    # Generate available HEX colours
    available_hex_colors = []

    for color in centers:
        b, g, r = [int(value) for value in color]
        hex_color = f"{r:02X}{g:02X}{b:02X}"
        available_hex_colors.append(hex_color)

    # Display available colours
    print("\nAvailable background colours:")

    for i, hex_color in enumerate(available_hex_colors):
        print(f"{i + 1}. #{hex_color}")

    # Ask user to select background colour
    while True:
        background_hex = input(
            "\nEnter background HEX colour: "
        ).strip().upper().lstrip("#")

        if background_hex in available_hex_colors:
            break

        print("Invalid HEX colour. Please select from the list.")

    # Load the cleaned background mask
    background_mask_path = (
        output_folder / f"mask_{background_hex}.png"
    )

    background_mask = cv2.imread(
        str(background_mask_path),
        cv2.IMREAD_GRAYSCALE
    )

    if background_mask is None:
        print("Error: Could not load background mask!")
        return

    # Invert background mask to create silhouette
    silhouette_mask = cv2.bitwise_not(background_mask)

    # Save silhouette
    silhouette_path = output_folder / "silhouette.png"

    cv2.imwrite(str(silhouette_path), silhouette_mask)

    print(f"\nSilhouette saved: {silhouette_path.name}")
