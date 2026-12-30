# pixels documentation

`pixels` works on raw image planes held in memory. It does not read or write image files.

## Pages

| Page | Contents |
|---|---|
| [Color and filters](color-and-filters.md) | RGB matrix on packed RGBA8, 3x3 filter on Gray8 |
| [Resizing](resize.md) | Exact area downscaling of 8-bit and 16-bit planes |
| [Resampling, blur, warp and masks](filters-and-warp.md) | Linear and Lanczos4 resize, Gaussian blur, affine warp, polygon mask, masked paste |
| [Cropping and channel swap](crop-and-channels.md) | Rectangle copies, red/blue swap |
| [Compositing](compositing.md) | Straight-alpha source-over |
| [Build and test](build-and-test.md) | Compiler requirements and test commands |

Source layout: [MODULE_MAP.md](../MODULE_MAP.md).

## Two kinds of plane

| Functions | Container | Stride unit |
|---|---|---|
| `rgba8_matrix`, `gray8_filter3` | `list[int]`, one element per pixel | pixels |
| `gray8_resize_area`, `gray8_resize_area_into` | `bytearray` | samples (one byte each) |
| All others | `bytearray` | bytes |

Stride is the distance from the start of one row to the start of the next, so it includes row padding. The buffer must hold at least `stride * height` elements, including the padding after the last row.

Invalid geometry, short storage and out-of-range arguments raise `ValueError`.
