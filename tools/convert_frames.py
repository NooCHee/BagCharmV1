
from PIL import Image
from pathlib import Path
import json

# Project paths
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "animations" / "src"
OUTPUT = ROOT / "animations" / "converted"

# Display configuration
FRAME_SIZE = 160
BACKGROUND = (0, 0, 0)


def convert_to_rgb565(image):
    """Convert an RGB image into 16-bit RGB565 bytes."""

    image = image.convert("RGB")
    data = bytearray()

    for r, g, b in image.getdata():

        # 8-bit RGB -> 5-bit red, 6-bit green, 5-bit blue
        rgb565 = (
            ((r >> 3) << 11)
            | ((g >> 2) << 5)
            | (b >> 3)
        )

        # Store high byte first
        data.extend(rgb565.to_bytes(2, "big"))

    return data


def process_gif(gif_path):

    gif = Image.open(gif_path)

    animation_name = gif_path.stem
    frame_count = gif.n_frames

    output_folder = OUTPUT / animation_name
    output_folder.mkdir(parents=True, exist_ok=True)

    manifest = {
        "name": animation_name,
        "width": FRAME_SIZE,
        "height": FRAME_SIZE,
        "format": "RGB565",
        "byte_order": "big_endian",
        "loop": True,
        "frames": []
    }

    print(f"\nConverting: {gif_path.name}")

    for index in range(frame_count):

        gif.seek(index)

        duration = gif.info.get("duration", 100)

        # Preserve transparency
        frame = gif.convert("RGBA")

        # Resize without stretching
        frame.thumbnail(
            (FRAME_SIZE, FRAME_SIZE),
            Image.Resampling.LANCZOS
        )

        # Create a square black background
        canvas = Image.new(
            "RGBA",
            (FRAME_SIZE, FRAME_SIZE),
            (*BACKGROUND, 255)
        )

        # Center the original frame
        x = (FRAME_SIZE - frame.width) // 2
        y = (FRAME_SIZE - frame.height) // 2

        canvas.alpha_composite(frame, (x, y))

        # Convert to RGB565
        rgb565_data = convert_to_rgb565(canvas)

        # Save binary frame
        filename = f"frame_{index:03d}.rgb565"

        with open(output_folder / filename, "wb") as file:
            file.write(rgb565_data)

        manifest["frames"].append({
            "file": filename,
            "duration_ms": duration
        })

        print(
            f"  Frame {index + 1}/{frame_count} "
            f"| {duration} ms "
            f"| {len(rgb565_data)} bytes"
        )

    # Save animation metadata
    with open(output_folder / "manifest.json", "w") as file:
        json.dump(manifest, file, indent=4)

    print(f"Finished: {animation_name}")


def main():

    OUTPUT.mkdir(parents=True, exist_ok=True)

    gifs = list(SOURCE.glob("*.gif"))

    if not gifs:
        print("No GIF files found!")
        return

    for gif_path in gifs:
        process_gif(gif_path)

    print("\nAll animations converted successfully!")


if __name__ == "__main__":
    main()
