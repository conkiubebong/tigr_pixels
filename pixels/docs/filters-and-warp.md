# Resampling, blur, warp and masks

Planes are `bytearray`, interleaved, any channel count (1 = mask or gray, 3 = BGR/RGB, 4 = RGBA; channels
are treated alike). Sources take a stride in bytes; results are tightly packed. Invalid input raises
`ValueError`. Added after v0.2.0, not released yet.

```tigr
from pixels import resize_linear, gaussian_blur, fill_polygon, blend_masked_at

def main() -> None:
    picture: bytearray = bytearray(64 * 64 * 3)
    mask: bytearray = bytearray(32 * 32)
    fill_polygon(mask, 32, 32, [4.0, 28.0, 16.0], [4.0, 4.0, 28.0])
    soft: bytearray = gaussian_blur(mask, 32, 32, 32, 1, 7, 0.0, "zero")
    patch: bytearray = resize_linear(picture, 64, 64, 192, 3, 32, 32)
    blend_masked_at(picture, patch, soft, 64, 64, 32, 32, 3, 16, 16)

main()
```

## Functions

```text
resize_linear(data, width, height, stride_bytes, channels, target_width, target_height) -> bytearray
resize_linear_into(data, out, ...)                       # reusable destination
resize_lanczos4(...) / resize_lanczos4_into(...)         # same arguments
gaussian_blur(data, width, height, stride_bytes, channels, size, sigma=0.0, border="reflect101")
warp_affine(data, width, height, stride_bytes, channels, matrix, target_width, target_height,
            inverse=False, border="constant", value=0)   # matrix [a, b, c, d, e, f]
fill_polygon(mask, width, height, xs, ys, value=255)     # pixel centres inside, even-odd
blend_masked_at(target, source, mask, width, height, source_width, source_height, channels, x, y)
```

## Compared with OpenCV

Measured against cv2 5.1.0 on a 317x243 3-channel random-texture picture:

| Call | Largest difference | Bytes that differ |
|---|---|---|
| `resize_linear` down / up | 0 / 1 | 0 % / 0.08 % |
| `resize_lanczos4` down / up | 1 / 1 | 0.21 % / 0.14 % |
| `gaussian_blur` 3 / 31 | 0 / 1 | 0 % / 7.2 % |
| `warp_affine` | 4 | 15 % |

`warp_affine` follows the fixed-point method (1/32 pixel) of OpenCV before 4.11; newer OpenCV
interpolates in floating point.

## Times

`tests/bench_filters.tg`, release build, one core of a Xeon E5-2686 v4: linear 400x500x3 to 256x256
3.9 ms, Lanczos4 11.7 ms, Gaussian 61 on a 400x500 mask 20 ms, affine warp 400x500x3 13 ms, masked
paste 0.8 ms.
