#!/usr/bin/env python3
"""uf2tobin.py: turn a .uf2 firmware file for the RP2040 or RP2350 into a raw
image that OpenOCD can program through a debug probe.

    python uf2tobin.py firmware.uf2 [firmware.bin]

A .uf2 file is a list of 512-byte blocks, each holding up to 476 bytes of the
program and the flash address they belong at. This puts them back together as
one image and prints the address to give OpenOCD.

https://mather.host/blog/debug-probe/
"""
import struct
import sys

MAGIC_START0 = 0x0A324655       # "UF2" and a newline
MAGIC_START1 = 0x9E5D5157
MAGIC_END = 0x0AB16F30
NOT_MAIN_FLASH = 0x00000001     # flag: a block to be skipped when writing flash
ABSOLUTE = 0xE48BFF57           # the extra first block of an RP2350 file: not part of the program
FLASH_START = 0x10000000
FLASH_END = 0x11000000          # 16 MB, the most the chips can address

FAMILIES = {
    0xE48BFF56: ("RP2040", "rp2040.cfg"),
    0xE48BFF59: ("RP2350 (Arm)", "rp2350.cfg"),
    0xE48BFF5A: ("RP2350 (RISC-V)", "rp2350.cfg"),
    0xE48BFF5B: ("RP2350 (Arm, non-secure)", "rp2350.cfg"),
}


def convert(src, dst):
    data = open(src, "rb").read()
    if not data or len(data) % 512:
        sys.exit(src + " is not a UF2 file: its length is not a multiple of 512 bytes")
    blocks = {}
    family = None
    for offset in range(0, len(data), 512):
        start0, start1, flags, address, size, _, _, family_id = struct.unpack_from("<8I", data, offset)
        (end,) = struct.unpack_from("<I", data, offset + 508)
        if start0 != MAGIC_START0 or start1 != MAGIC_START1 or end != MAGIC_END or size > 476:
            sys.exit(src + " is not a UF2 file: block %d is damaged" % (offset // 512))
        if flags & NOT_MAIN_FLASH or family_id == ABSOLUTE:
            continue
        if not FLASH_START <= address < FLASH_END:
            sys.exit("block %d is for address 0x%08X, which is not in the flash" % (offset // 512, address))
        if family is None:
            family = family_id
        blocks[address] = data[offset + 32:offset + 32 + size]
    if not blocks:
        sys.exit(src + " has nothing in it to program")
    first = min(blocks)
    last = max(blocks)
    image = bytearray(b"\xff" * (last + len(blocks[last]) - first))
    for address, payload in blocks.items():
        image[address - first:address - first + len(payload)] = payload
    with open(dst, "wb") as f:
        f.write(image)
    chip, config = FAMILIES.get(family, ("an unknown chip (family 0x%08X)" % (family or 0), "?"))
    print("%s: %d bytes for the %s" % (dst, len(image), chip))
    print("load address 0x%08X, OpenOCD target file target/%s" % (first, config))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    source = sys.argv[1]
    if len(sys.argv) == 3:
        target = sys.argv[2]
    elif source.lower().endswith(".uf2"):
        target = source[:-4] + ".bin"
    else:
        target = source + ".bin"
    convert(source, target)
