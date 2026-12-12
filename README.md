# Tigr Pixels

Tigr Pixels provides native image-plane operations for Tigr programs. It includes an RGB color matrix, a 3×3 grayscale filter, exact area downscaling, interleaved cropping, in-place source-over compositing and an in-place red/blue swap.

## Use and test

Use DaoMai 0.2.4 or newer on x64. ARM64 and ARMv7 native builds need the buffer operations from Tigr commit 5b61942 or a later compiler build. Place the `pixels/` directory in the consumer's `modules/` directory or add the checkout to the DaoMai import path.

```python
from pixels import rgba8_matrix

identity: list[int] = [256, 0, 0, 0, 0, 256, 0, 0, 0, 0, 256, 0]
result: list[int] = rgba8_matrix([0xff4080c0], 1, 1, 1, identity)
print(result[0])
```

```sh
daomai run --path . tests/pixels_test.tg
daomai run --path . tests/rgba_test.tg
daomai run --path . tests/area_test.tg
daomai run --path . tests/crop_test.tg
daomai run --path . tests/composite_test.tg
```

- `rgba8_matrix(data, width, height, stride, matrix)` reads straight-alpha RGBA8 packed as 0xAABBGGRR. It applies a row-major 3×4 affine transform to RGB with coefficient scale 256 and preserves alpha.
- `gray8_filter3(data, width, height, stride, weights, divisor, bias)` applies a row-major 3×3 correlation to Gray8 with replicated edges. It divides the sum, adds the bias and clips to the byte range.

For the two list-based operations, stride is measured in pixels. Supply at least stride × height samples. Both functions skip padding, return a new tightly packed list, and leave the input unchanged. Invalid geometry or coefficients raise `ValueError`. The kernels use scalar integer arithmetic. Large color transforms whose rows each select at most one RGB input use one 256-entry table per input channel. Each table stores contributions to the output channels.

- `rgba8_swap_rb_in_place(data, width, height, stride_bytes)` swaps the red and blue bytes of an interleaved RGBA8 plane while preserving alpha, green and row padding. Supply a `bytearray` with enough space for all padded rows. Invalid geometry raises `ValueError` before the buffer is changed.


### Interleaved cropping and area resize

- `crop_interleaved(data, width, height, stride_bytes, pixel_bytes, x, y, crop_width, crop_height)` copies a rectangle without interpreting its sample bytes. Coordinates are zero-based. The rectangle must fit in the source.
- `resize_area(data, width, height, stride_bytes, channels, sample_depth, target_width, target_height)` shrinks Gray, GrayAlpha, RGB and RGBA planes. Samples are 8-bit or big-endian 16-bit. A positive target must fit in the source on both axes. Two or four channels use straight alpha in the last channel. Partial pixels contribute area times alpha to the color average. This preserves edge colors around transparent pixels. The kernel rounds once per channel in the stored sample space. No coverage produces zero channels except in an identity resize, which preserves the original samples.
- `crop_interleaved_into` and `resize_area_into` take a reusable byte buffer as their second argument. The source may be the same buffer. Rows are packed in the output, and the destination suffix is preserved. The input contains all padded rows.

The test driver and Python oracle in `tests/check_transforms.py` exercise both depths, all channel counts, noninteger ratios, padding, short storage and in-place operations.

### RGBA8 cropping

- `rgba8_crop(data, width, height, stride_bytes, x, y, crop_width, crop_height)` returns a tightly packed copy of the rectangle.
- `rgba8_crop_into(data, out, width, height, stride_bytes, x, y, crop_width, crop_height)` writes to a reusable buffer. Pass `data` as `out` to compact in place. The destination's length and suffix are preserved.

Coordinates start at the top-left in pixels. Stride is in bytes and includes any padding. An invalid rectangle, truncated source or short destination raises `ValueError` before writing.

### RGBA compositing

`rgba8_over_in_place(foreground, background, width, height, stride_bytes)` composites straight-alpha RGBA8 over the background in its existing buffer. Pass the same geometry and byte stride for both planes. A transparent foreground leaves the corresponding background bytes unchanged, and opaque foreground pixels replace the background pixels. The function uses the stored RGB sample values and rounds each output byte to nearest with ties up. The caller controls the input color space. Padding is preserved and either buffer may also be the other argument. Invalid geometry or truncated input raises `ValueError` before any writes. [Porter–Duff source-over](https://www.w3.org/TR/compositing-1/#porterduffcompositingoperators_srcover)

`rgba_over_at(foreground, background, front_width, front_height, front_stride_bytes, back_width, back_height, back_stride_bytes, x, y, sample_depth=8)` composites straight RGBA8 or big-endian RGBA16 at signed coordinates. The output is a tightly packed copy at the background dimensions. It clips the overlap and preserves both inputs, including when the buffers alias. Fully transparent foreground keeps the original background samples.

### Gray8 downscaling

`gray8_resize_area(data, width, height, stride, target_width, target_height)` returns a tightly packed `bytearray`. Each output pixel is the exact area-weighted average of the source samples it covers, with ties rounded up. The target must be positive and fit within the original dimensions. The source buffer must contain all rows, including padding.

`gray8_resize_area_into(data, out, width, height, stride, target_width, target_height)` writes into the first `target_width * target_height` slots of an existing destination. Reuse that buffer across frames, or pass `data` as the destination to compact the image in place. Invalid geometry or insufficient storage raises `ValueError` before writing.

Use the code under MIT or Apache-2.0, at your option. See [LICENSE-MIT](LICENSE-MIT) and [LICENSE-APACHE](LICENSE-APACHE).
