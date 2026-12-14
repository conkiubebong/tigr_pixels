# Color and filters

Both functions take a `list[int]` with one element per pixel. `stride` is measured in pixels and must be at least `width`. Both skip row padding, return a new tightly packed list of `width * height` elements and leave the input unchanged. The kernels use scalar integer arithmetic.

## Color matrix

`rgba8_matrix(data, width, height, stride, matrix)`

- A pixel is straight-alpha RGBA8 packed as `0xAABBGGRR`: red is in the low byte.
- `matrix` is a row-major 3x4 affine transform of RGB, 12 coefficients. Each row gives one output channel (red, green, blue) as `red, green, blue, offset`.
- 256 is one unit, for the offset column too: an offset of `2560` adds 10.
- Results are divided by 256 and clamped to 0..255. Alpha is copied.
- Each coefficient must be within -1048576..1048576.

This example swaps red and blue, and adds 10 to green:

```tigr
from pixels import rgba8_matrix

def main() -> None:
    matrix: list[int] = [0, 0, 256, 0, 0, 256, 0, 2560, 256, 0, 0, 0]
    out: list[int] = rgba8_matrix([0x80403020], 1, 1, 1, matrix)
    print(out[0] == 0x80203a40)    # True

main()
```

For planes of 1024 pixels or more whose matrix rows each use at most one input channel, the function builds one 256-entry table per output channel and looks results up in it. The output is the same as with the full calculation.

## 3x3 filter

`gray8_filter3(data, width, height, stride, weights, divisor, bias)`

- `weights` is a row-major 3x3 kernel, 9 values, each within -65535..65535. It is applied as a correlation (not flipped).
- Pixels outside the plane repeat the nearest edge pixel.
- The weighted sum is divided by `divisor` (at least 1) with floor division, then `bias` (-65535..65535) is added and the result is clamped to 0..255.
- Only the low 8 bits of each input element are read.

A box blur:

```tigr
from pixels import gray8_filter3

def main() -> None:
    plane: list[int] = [0, 60, 255, 120, 180, 255]    # 2x2, stride 3
    box: list[int] = [1, 1, 1, 1, 1, 1, 1, 1, 1]
    out: list[int] = gray8_filter3(plane, 2, 2, 3, box, 9, 0)
    print(out[0], out[1], out[2], out[3])    # 60 80 100 120

main()
```
