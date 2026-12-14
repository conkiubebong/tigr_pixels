# Compositing

Both functions apply [Porter-Duff source-over](https://www.w3.org/TR/compositing-1/#porterduffcompositingoperators_srcover) to straight (not premultiplied) alpha. Each output sample is rounded to nearest with ties up, using the stored sample values: the caller controls the color space. Where the foreground alpha is zero, the background pixel is kept byte for byte.

## Same-size planes, in place

`rgba8_over_in_place(foreground, background, width, height, stride_bytes)` composites RGBA8 `foreground` over `background` and writes into `background`.

- Both planes have the same geometry and byte stride.
- Opaque foreground pixels replace the background pixels.
- Row padding is preserved.
- Both arguments may be the same buffer.
- Invalid geometry or truncated input raises `ValueError` before any write.

```tigr
from pixels import rgba8_over_in_place

def main() -> None:
    front: bytearray = bytearray(4)    # half-transparent white
    front[0] = u8(255)
    front[1] = u8(255)
    front[2] = u8(255)
    front[3] = u8(128)
    back: bytearray = bytearray(4)     # opaque black
    back[3] = u8(255)
    rgba8_over_in_place(front, back, 1, 1, 4)
    print(int(back[0]), int(back[1]), int(back[2]), int(back[3]))    # 128 128 128 255

main()
```

## Positioned layers

`rgba_over_at(foreground, background, front_width, front_height, front_stride_bytes, back_width, back_height, back_stride_bytes, x, y, sample_depth=8)` returns a new tightly packed image with the dimensions of the background.

- `sample_depth` is 8 (RGBA8) or 16 (RGBA16, big-endian), for both planes.
- `x` and `y` place the top left of the foreground relative to the background. They may be negative.
- The overlap is clipped to the background. A foreground entirely outside it gives a packed copy of the background.
- Neither input changes, and they may be the same buffer.

```tigr
from pixels import rgba_over_at

def main() -> None:
    back: bytearray = bytearray(8)     # 2x1, transparent
    front: bytearray = bytearray(4)    # one opaque pixel
    front[0] = u8(9)
    front[3] = u8(255)
    out: bytearray = rgba_over_at(front, back, 1, 1, 4, 2, 1, 8, 1, 0)
    print(int(out[0]), int(out[4]), int(out[7]))    # 0 9 255

main()
```
