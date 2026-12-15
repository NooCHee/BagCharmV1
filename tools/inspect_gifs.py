
from PIL import Image
from pathlib import Path

GIF_FOLDER = Path("animations/src")

for gif_path in GIF_FOLDER.glob("*.gif"):

    gif = Image.open(gif_path)

    frames = gif.n_frames
    width, height = gif.size

    durations = []

    for frame in range(frames):
        gif.seek(frame)
        durations.append(gif.info.get("duration", 100))

    print(f"\nGIF: {gif_path.name}")
    print(f"Dimensions: {width} x {height}")
    print(f"Frames: {frames}")
    print(f"Total duration: {sum(durations)} ms")
    print(f"Average frame duration: {sum(durations) / frames:.1f} ms")
