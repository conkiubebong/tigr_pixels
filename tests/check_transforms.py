# SPDX-License-Identifier: MIT OR Apache-2.0
"""Verify area and crop across depths, alpha, strides and in-place writes."""

import argparse
from pathlib import Path
from random import Random
import subprocess
from tempfile import TemporaryDirectory


def rgba_area(rows, width, height, channels, target_width, target_height):
    """Brute-force integer overlap in a common rational coordinate grid."""
    if (width, height) == (target_width, target_height):
        return [sample for row in rows for pixel in row for sample in pixel]
    has_alpha = channels in (2, 4)
    output = []
    for oy in range(target_height):
        for ox in range(target_width):
            total = 0
            weights = 0
            colors = [0] * (channels - has_alpha)
            for sy, row in enumerate(rows):
                h = max(0, min((sy + 1) * target_height, (oy + 1) * height)
                        - max(sy * target_height, oy * height))
                for sx, pixel in enumerate(row):
                    w = max(0, min((sx + 1) * target_width, (ox + 1) * width)
                            - max(sx * target_width, ox * width))
                    area = h * w
                    covered = area * pixel[-1] if has_alpha else area
                    total += area
                    weights += covered
                    for c in range(len(colors)):
                        colors[c] += pixel[c] * covered
            assert total == width * height
            output.extend((value + weights // 2) // weights if weights else 0 for value in colors)
            if has_alpha:
                output.append((weights + total // 2) // total)
    return output


def pack(samples, step):
    return b"".join(value.to_bytes(step, "big") for value in samples)


def verify(exe, scratch):
    rng = Random(196)
    source = scratch / "ảnh gốc.raw"
    target = scratch / "kết quả.raw"
    tests = 0

    def run(op, data, geometry, expected=None):
        source.write_bytes(data)
        target.unlink(missing_ok=True)
        result = subprocess.run([exe, op, source, target, *map(str, geometry)], capture_output=True)
        if expected is None:
            assert result.returncode == 1 and result.stderr and not target.exists(), (op, geometry, result)
        else:
            assert result.returncode == 0 and not result.stderr, (op, geometry, result)
            assert target.read_bytes() == expected, (op, geometry)
        assert source.read_bytes() == data

    for depth in (8, 16):
        step = depth // 8
        for channels in range(1, 5):
            for width, height in ((1, 1), (1, 9), (9, 1), (2, 2), (8, 6), (11, 7), (9, 13)):
                padding = 3
                stride = width * channels * step + padding
                rows = [[tuple(rng.randrange(1 << depth) if c != channels - 1 or channels % 2
                               else rng.choice((0, (1 << depth) - 1, rng.randrange(1 << depth)))
                               for c in range(channels)) for _ in range(width)] for _ in range(height)]
                encoded = b"".join(pack((v for pixel in row for v in pixel), step) + b"pad" for row in rows)
                geom = (width, height, stride, channels, depth)
                x, y = width // 2, height // 2
                w, h = width - x, height - y
                cropped = pack((v for row in rows[y:y + h] for pixel in row[x:x + w] for v in pixel), step)
                for mode in ("crop", "crop-in-place"):
                    run(mode, encoded, (*geom, x, y, w, h), cropped)
                    tests += 1
                for tw, th in {(1, 1), (width, height), (max(1, width // 2), max(1, height // 2)), (max(1, width - 1), height)}:
                    expected = pack(rgba_area(rows, width, height, channels, tw, th), step)
                    for mode in ("area", "area-in-place"):
                        run(mode, encoded, (*geom, 0, 0, tw, th), expected)
                        tests += 1
    run("area", bytes(16), (2, 2, 8, 4, 8, 0, 0, 3, 1))
    run("area-in-place", bytes(16), (2, 2, 8, 4, 12, 0, 0, 1, 1))
    run("area", bytes(15), (2, 2, 8, 4, 8, 0, 0, 1, 1))
    run("crop", bytes(16), (2, 2, 8, 4, 8, 1, 0, 2, 1))
    run("crop-in-place", bytes(16), (2, 2, 8, 4, 8, -1, 0, 1, 1))
    print(f"PASS {tests} exact transforms and 5 geometry rejections")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("executable", type=Path)
    args = parser.parse_args()
    with TemporaryDirectory(prefix="pixels transform ") as directory:
        verify(args.executable.resolve(), Path(directory))
