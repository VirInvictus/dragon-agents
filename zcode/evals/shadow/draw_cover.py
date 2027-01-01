"""Draw a plain cover with block letters, so no font or image tool is needed.

usage: draw_cover.py OUT.png LINE...
"""

import struct
import sys
import zlib

# Seven rows of five pixels for each letter the evals use.
LETTERS = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "D": "11110 10001 10001 10001 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "11111 00100 00100 00100 00100 00100 11111",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    " ": "00000 00000 00000 00000 00000 00000 00000",
}
SCALE, WIDTH, HEIGHT = 9, 640, 900


def draw(lines):
    page = [bytearray(b"\xff" * WIDTH) for _ in range(HEIGHT)]
    for number, line in enumerate(lines):
        left = (WIDTH - len(line) * 6 * SCALE) // 2
        top = 200 + number * 12 * SCALE
        for place, letter in enumerate(line):
            for y, bits in enumerate(LETTERS[letter].split()):
                for x, bit in enumerate(bits):
                    if bit == "1":
                        start = left + (place * 6 + x) * SCALE
                        for row in range(top + y * SCALE, top + (y + 1) * SCALE):
                            page[row][start : start + SCALE] = bytes(SCALE)
    return page


def chunk(kind, data):
    check = struct.pack(">I", zlib.crc32(kind + data))
    return struct.pack(">I", len(data)) + kind + data + check


def main():
    out, *lines = sys.argv[1:]
    rows = b"".join(b"\0" + bytes(row) for row in draw(lines))
    header = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 0, 0, 0, 0)
    with open(out, "wb") as file:
        file.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header))
        file.write(chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))


if __name__ == "__main__":
    main()
