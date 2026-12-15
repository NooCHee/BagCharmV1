
from machine import Pin, SPI
from config import (
    DISPLAY_WIDTH,
    DISPLAY_HEIGHT,
    SPI_BAUDRATE,
    PIN_SCK,
    PIN_MOSI,
    PIN_CS,
    PIN_DC,
    PIN_RST
)

from st7735 import ST7735


def initialize_display():

    spi = SPI(
        1,
        baudrate=SPI_BAUDRATE,
        polarity=0,
        phase=0,
        sck=Pin(PIN_SCK),
        mosi=Pin(PIN_MOSI),
        miso=None
    )

    display = ST7735(
        spi,
        PIN_CS,
        PIN_DC,
        PIN_RST,
        width=DISPLAY_WIDTH,
        height=DISPLAY_HEIGHT
    )

    return display
