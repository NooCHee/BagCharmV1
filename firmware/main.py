
from display import initialize_display
from animation_player import play_all_animations


def main():

    print("Starting Bag Charm...")

    display = initialize_display()

    print("Display initialized.")

    play_all_animations(display)


main()
