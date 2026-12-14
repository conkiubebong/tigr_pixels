# Cropping and channel swap

All functions here work on a `bytearray`. `width`, `height` and the rectangle are in pixels; `stride_bytes` is in bytes and includes row padding. Coordinates start at the top left and are zero-based.

## Cropping

| Function | Result |
|---|---|
| `crop_interleaved(data, width, height, stride_bytes, pixel_bytes, x, y, crop_width, crop_height)` | new `bytearray` |
| `crop_interleaved_into(data, out, width, height, stride_bytes, pixel_bytes, x, y, crop_width, crop_height)` | written into `out` |
| `rgba8_crop(data, width, height, stride_bytes, x, y, crop_width, crop_height)` | new `bytearray` |
| `rgba8_crop_into(data, out, width, height, stride_bytes, x, y, crop_width, crop_height)` | written into `out` |

The rows of the result are tightly packed. Pixel bytes are copied without interpretation, so `crop_interleaved` works for any pixel size. The `rgba8_` forms are the same with 4 bytes per pixel.

The rectangle must have positive dimensions and lie entirely inside the plane; it is not clipped.

With the `_into` forms, `out` may be `data` to compact in place. The length of `out` and the bytes after the result do not change. Invalid input or a destination that is too small raises `ValueError` before writing.

```tigr
from pixels import crop_interleaved

def main() -> None:
    data: bytearray = bytearray(12)    # 3x2, one byte per pixel, stride 6
    for i in range(12):
        data[i] = u8(i)
    out: bytearray = crop_interleaved(data, 3, 2, 6, 1, 1, 0, 2, 2)
    print(int(out[0]), int(out[1]), int(out[2]), int(out[3]))    # 1 2 7 8

main()
```

## Red/blue swap

`rgba8_swap_rb_in_place(data, width, height, stride_bytes)` swaps the first and third byte of every 4-byte pixel, converting RGBA to BGRA or back. Green, alpha and row padding do not change. Invalid geometry raises `ValueError` before the buffer is changed.

```tigr
from pixels import rgba8_swap_rb_in_place

def main() -> None:
    pixel: bytearray = bytearray(4)
    pixel[0] = u8(1)
    pixel[1] = u8(2)
    pixel[2] = u8(3)
    pixel[3] = u8(4)
    rgba8_swap_rb_in_place(pixel, 1, 1, 4)
    print(int(pixel[0]), int(pixel[1]), int(pixel[2]), int(pixel[3]))    # 3 2 1 4

main()
```
