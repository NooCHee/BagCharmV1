
import time
import json

from config import (
    DISPLAY_WIDTH,
    DISPLAY_HEIGHT,
    FRAME_WIDTH,
    FRAME_HEIGHT,
    ANIMATION_FOLDER,
    ANIMATIONS
)



def show_frame(display, folder, filename):

    path = ANIMATION_FOLDER + "/" + folder + "/" + filename

    x_offset = (FRAME_WIDTH - DISPLAY_WIDTH) // 2
    row_bytes = DISPLAY_WIDTH * 2
    skip_bytes = x_offset * 2

    with open(path, "rb") as file:

        for y in range(DISPLAY_HEIGHT):

            file.seek(y * FRAME_WIDTH * 2 + skip_bytes)

            row = file.read(row_bytes)

            display.blit_buffer(
                row,
                0,
                y,
                DISPLAY_WIDTH,
                1
            )


def play_animation(display, animation_name):

    folder = ANIMATION_FOLDER + "/" + animation_name
    manifest_path = folder + "/manifest.json"

    with open(manifest_path, "r") as file:
        manifest = json.load(file)

    for frame_info in manifest["frames"]:

        filename = frame_info["file"]
        duration = frame_info["duration_ms"]

        show_frame(display, animation_name, filename)

        time.sleep_ms(duration)


def play_all_animations(display):

    while True:

        for animation in ANIMATIONS:

            print("Playing:", animation)

            play_animation(display, animation)
