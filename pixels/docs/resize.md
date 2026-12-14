# Resizing

Exact box-area downscaling: each output pixel is the area-weighted average of the source pixels it covers, rounded once per channel with ties up. Upscaling is not supported: the target must be positive and no larger than the source on either axis.

## Interleaved 8-bit and 16-bit

`resize_area(data, width, height, stride_bytes, channels, sample_depth, target_width, target_height)` returns a tightly packed `bytearray`.

- `channels` is 1 to 4: Gray, GrayAlpha, RGB, RGBA.
- `sample_depth` is 8 or 16. 16-bit samples are big-endian.
- With 2 or 4 channels the last one is straight alpha. Colors are weighted by area times alpha, so transparent pixels do not darken the edges next to them.
- Averaging happens on the stored sample values; no color space conversion is done.
- Where the covered alpha is zero, all channels of the output pixel are zero. The exception is a resize to the same dimensions, which keeps the original samples.
- `width * height` must not exceed 2147483647.

```tigr
from pixels import resize_area

def main() -> None:
    # Two RGBA8 pixels: opaque red, then fully transparent green.
    data: bytearray = bytearray(8)
    data[0] = u8(255)
    data[3] = u8(255)
    data[5] = u8(255)
    out: bytearray = resize_area(data, 2, 1, 8, 4, 8, 1, 1)
    print(int(out[0]), int(out[1]), int(out[2]), int(out[3]))    # 255 0 0 128

main()
```

## Gray8

`gray8_resize_area(data, width, height, stride, target_width, target_height)` is the single-channel 8-bit case. `stride` is in samples.

## Reusing a buffer

`resize_area_into` and `gray8_resize_area_into` take the destination as their second argument:

- `resize_area_into(data, out, width, height, stride_bytes, channels, sample_depth, target_width, target_height)`
- `gray8_resize_area_into(data, out, width, height, stride, target_width, target_height)`

The packed result is written to the start of `out`. The length of `out` and the bytes after the result do not change. `out` may be `data` itself. Invalid input or a destination that is too small raises `ValueError` before anything is written.

```tigr
from pixels import gray8_resize_area_into

def main() -> None:
    frame: bytearray = bytearray(4)    # 2x2
    frame[0] = u8(10)
    frame[1] = u8(20)
    frame[2] = u8(30)
    frame[3] = u8(41)
    gray8_resize_area_into(frame, frame, 2, 2, 2, 1, 1)
    print(int(frame[0]), len(frame))    # 25 4

main()
```
