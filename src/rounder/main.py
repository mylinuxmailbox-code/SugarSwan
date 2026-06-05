import argparse
import sys
from PIL import Image, ImageDraw

def round_corners(image, radius):
    """Adds rounded corners to an image."""
    mask = Image.new('L', image.size, 0)
    draw = ImageDraw.Draw(mask)

    # Draw a rounded rectangle on the mask
    # The bounding box is (0, 0, width - 1, height - 1)
    width, height = image.size
    draw.rounded_rectangle((0, 0, width - 1, height - 1), radius=radius, fill=255)

    # Apply the mask to the image
    result = image.copy()
    result.putalpha(mask)
    return result

def main():
    parser = argparse.ArgumentParser(description="Round the corners of an image.")
    parser.add_argument("input", help="Path to the input image")
    parser.add_argument("output", help="Path to the output image (should be PNG for transparency)")
    parser.add_argument("-r", "--radius", type=int, default=20, help="Radius of the corners (default: 20)")

    args = parser.parse_args()

    try:
        with Image.open(args.input) as img:
            # Ensure image has an alpha channel or is in a mode that supports it
            if img.mode != 'RGBA':
                img = img.convert('RGBA')

            rounded_img = round_corners(img, args.radius)

            # Warn user if output extension is not .png
            if not args.output.lower().endswith('.png'):
                print("Warning: Output format should be PNG to support transparency.", file=sys.stderr)

            rounded_img.save(args.output)
            print(f"Successfully saved rounded image to {args.output}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
