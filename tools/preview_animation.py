
from PIL import Image
from pathlib import Path
import json
import time

ROOT = Path(__file__).resolve().parents[1]
CONVERTED = ROOT / "animations" / "converted"

animations = [
    folder for folder in CONVERTED.iterdir()
    if folder.is_dir()
]

print("\nAvailable animations:")

for i, folder in enumerate(animations):
    print(f"{i + 1}. {folder.name}")

choice = int(input("\nChoose animation number: ")) - 1

selected = animations[choice]

with open(selected / "manifest.json") as file:
    manifest = json.load(file)

width = manifest["width"]
height = manifest["height"]

print(f"\nPlaying: {manifest['name']}")
print(f"Frames: {len(manifest['frames'])}")


def decode_rgb565(data):

    image = Image.new("RGB", (width, height))
    pixels = []

    for i in range(0, len(data), 2):

        # Read big-endian RGB565
        value = (data[i] << 8) | data[i + 1]

        # Extract RGB channels
        r = (value >> 11) & 0x1F
        g = (value >> 5) & 0x3F
        b = value & 0x1F

        # Expand to 8-bit channels
        r = (r << 3) | (r >> 2)
        g = (g << 2) | (g >> 4)
        b = (b << 3) | (b >> 2)

        pixels.append((r, g, b))

    image.putdata(pixels)

    return image


frames = []

for frame_info in manifest["frames"]:

    path = selected / frame_info["file"]

    with open(path, "rb") as file:
        data = file.read()

    expected_size = width * height * 2

    if len(data) != expected_size:
        raise ValueError(
            f"{path.name}: expected {expected_size} bytes, "
            f"got {len(data)}"
        )

    image = decode_rgb565(data)

    image = image.resize((480, 480))

    frames.append((image, frame_info["duration_ms"]))


try:
    while True:
        for image, duration in frames:
            image.show()
            time.sleep(duration / 1000)

except KeyboardInterrupt:
    print("\nPreview stopped.")
