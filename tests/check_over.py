# SPDX-License-Identifier: MIT OR Apache-2.0
"""Independent positioned source-over oracle for the Tigr Pixels driver."""

import argparse
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory


def pixel(high, low, maximum):
    alpha_high = high[3]
    alpha_low = low[3]
    if alpha_high == 0:
        return low
    alpha = maximum * (alpha_high + alpha_low) - alpha_high * alpha_low
    channels = []
    for front, back in zip(high[:3], low[:3]):
        premultiplied_back = back * alpha_low
        value = maximum * premultiplied_back + alpha_high * (maximum * front - premultiplied_back)
        channels.append((2 * value + alpha) // (2 * alpha))
    return (*channels, (2 * alpha + maximum) // (2 * maximum))


def oracle(front, back, fg, bg, x, y, depth):
    fw, fh, fs = fg
    bw, bh, bs = bg
    step = depth // 8
    maximum = (1 << depth) - 1
    output = bytearray()

    def samples(raw, offset):
        return tuple(int.from_bytes(raw[at:at + step], "big") for at in range(offset, offset + 4 * step, step))

    for row in range(bh):
        for col in range(bw):
            low = samples(back, row * bs + col * 4 * step)
            fy, fx = row - y, col - x
            result = low
            if 0 <= fx < fw and 0 <= fy < fh:
                high = samples(front, fy * fs + fx * 4 * step)
                result = pixel(high, low, maximum)
            for value in result:
                output.extend(value.to_bytes(step, "big"))
    return output


def verify(driver, folder):
    foreground = folder / "lớp trước.raw"
    background = folder / "lớp nền.raw"
    output = folder / "đã ghép.raw"
    rng = Random(7428)

    def raster(width, height, stride, depth):
        step = depth // 8
        count = width * 4 * step
        maximum = (1 << depth) - 1
        data = bytearray(rng.randbytes(stride * height))
        for y in range(height):
            for at in range(y * stride + 3 * step, y * stride + count, 4 * step):
                alpha = rng.choice((0, 1, maximum, maximum - 1, rng.randrange(maximum + 1)))
                data[at:at + step] = alpha.to_bytes(step, "big")
        return data

    def test(front, back, fg, bg, x, y, depth, alias=False, reject=False):
        foreground.write_bytes(front)
        background.write_bytes(back)
        output.unlink(missing_ok=True)
        cmd = [driver, foreground, background, output, *map(str, (*fg, *bg, x, y, depth)),
               "alias" if alias else "distinct"]
        proc = subprocess.run(cmd, capture_output=True)
        if reject:
            assert proc.returncode == 1 and proc.stderr and not output.exists(), proc
        else:
            assert proc.returncode == 0 and not proc.stderr, proc
            assert output.read_bytes() == oracle(front, front if alias else back, fg, bg, x, y, depth), cmd
        assert foreground.read_bytes() == front and background.read_bytes() == back

    cases = 0
    for depth in (8, 16):
        step = depth // 8
        for i in range(96):
            fw, fh, bw, bh = (rng.randrange(1, 12) for _ in range(4))
            fg = (fw, fh, fw * 4 * step + i % 4)
            bg = (bw, bh, bw * 4 * step + i % 7)
            front, back = raster(*fg, depth), raster(*bg, depth)
            x, y = rng.randrange(-fw - 1, bw + 2), rng.randrange(-fh - 1, bh + 2)
            test(front, back, fg, bg, x, y, depth)
            cases += 1
        g = (11, 7, 11 * 4 * step + 3)
        both = raster(*g, depth)
        for x, y in ((-5, -2), (4, 3), (0, 0), (-(1 << 63), 0), (0, (1 << 63) - 1), (11, 0), (0, -7)):
            test(both, both, g, g, x, y, depth, alias=True)
            cases += 1
        test(both[:-1], both, g, g, 0, 0, depth, reject=True)
        test(both, both[:-1], g, g, 0, 0, depth, reject=True)
        test(both, both, (11, 7, 1), g, 0, 0, depth, reject=True)
    test(bytes(16), bytes(16), (2, 2, 8), (2, 2, 8), 0, 0, 12, reject=True)
    print(f"PASS {cases} source-over cases and 7 invalid planes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("driver", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="pixels composite ") as directory:
        verify(args.driver.resolve(), Path(directory))
