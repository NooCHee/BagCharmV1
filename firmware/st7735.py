
from machine import Pin
import time

class ST7735:

    def __init__(self, spi, cs, dc, rst,
                 width=128, height=160):

        self.spi = spi
        self.cs = Pin(cs, Pin.OUT)
        self.dc = Pin(dc, Pin.OUT)
        self.rst = Pin(rst, Pin.OUT)

        self.width = width
        self.height = height

        self.cs.value(1)
        self.reset()
        self.init_display()

    def reset(self):
        self.rst.value(1)
        time.sleep_ms(50)
        self.rst.value(0)
        time.sleep_ms(50)
        self.rst.value(1)
        time.sleep_ms(150)

    def write_cmd(self, cmd):
        self.cs.value(0)
        self.dc.value(0)
        self.spi.write(bytes([cmd]))
        self.cs.value(1)

    def write_data(self, data):
        self.cs.value(0)
        self.dc.value(1)
        self.spi.write(data)
        self.cs.value(1)

    def init_display(self):
        self.write_cmd(0x01)
        time.sleep_ms(150)

        self.write_cmd(0x11)
        time.sleep_ms(120)

        self.write_cmd(0xB1)
        self.write_data(b'\x01\x2C\x2D')

        self.write_cmd(0xB2)
        self.write_data(b'\x01\x2C\x2D')

        self.write_cmd(0xB3)
        self.write_data(b'\x01\x2C\x2D\x01\x2C\x2D')

        self.write_cmd(0xB4)
        self.write_data(b'\x07')

        self.write_cmd(0xC0)
        self.write_data(b'\xA2\x02\x84')

        self.write_cmd(0xC1)
        self.write_data(b'\xC5')

        self.write_cmd(0xC2)
        self.write_data(b'\x0A\x00')

        self.write_cmd(0xC3)
        self.write_data(b'\x8A\x2A')

        self.write_cmd(0xC4)
        self.write_data(b'\x8A\xEE')

        self.write_cmd(0xC5)
        self.write_data(b'\x0E')

        self.write_cmd(0x3A)
        self.write_data(b'\x05')

        self.write_cmd(0x36)
        self.write_data(b'\xC8')

        self.write_cmd(0x29)
        time.sleep_ms(100)

    def set_window(self, x0, y0, x1, y1):
        self.write_cmd(0x2A)
        self.write_data(bytes([
            0, x0, 0, x1
        ]))

        self.write_cmd(0x2B)
        self.write_data(bytes([
            0, y0, 0, y1
        ]))

        self.write_cmd(0x2C)

    def blit_buffer(self, buffer, x, y, width, height):

      self.set_window(
        x, y,
        x + width - 1,
        y + height - 1
    )

      self.cs.value(0)
      self.dc.value(1)

      self.spi.write(buffer)

      self.cs.value(1)
