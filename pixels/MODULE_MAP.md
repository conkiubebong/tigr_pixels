# Pixels module map

| Path | Responsibility |
| --- | --- |
| `pixels/__init__.tg` | Public import, RGB matrices and grayscale filtering |
| `pixels/_area.tg` | Exact Gray8 box-area downscaling |
| `pixels/_area_color.tg` | Interleaved 8-bit and 16-bit area resizing with alpha weighting |
| `pixels/_resample.tg` | Bilinear and Lanczos4 resize (OpenCV arithmetic) |
| `pixels/_blur.tg` | Separable Gaussian blur |
| `pixels/_warp.tg` | Bilinear affine warp |
| `pixels/_mask.tg` | Polygon fill and masked paste |
| `tests/filters_test.tg`, `tests/bench_filters.tg` | Checks, memory check and times of those four |
| `pixels/_interleaved.tg` | Crop, shape validation and row copies |
| `pixels/_rgba.tg` | RGBA8 crop, in-place source-over and channel swap |
| `pixels/_rgba_over.tg` | Clipped straight-alpha source-over for RGBA8 and RGBA16 |
| `tests/check_transforms.py`, `tests/transform_driver.tg` | Exact color area, crop, stride and in-place checks |
| `tests/check_over.py`, `tests/over_driver.tg` | Positioned compositing, independent arithmetic, aliasing and padding |
| `tests/area_test.tg` | Area-resize arithmetic, overlap, stride and destination reuse |
| `tests/pixels_test.tg` | Color matrices, grayscale arithmetic and invalid geometry |
| `tests/rgba_test.tg` | Byte-buffer channel and stride checks |
| `tests/crop_test.tg` | Tight and padded RGBA8 crops, reuse and invalid bounds |
| `tests/composite_test.tg` | All 65,536 alpha pairs, padding, aliasing and validation |
| `pixels/docs/` | User documentation, indexed by `pixels/docs/README.md` |
| `pixels/LICENSE-MIT`, `pixels/LICENSE-APACHE`, `pixels/LICENSE-UPSTREAM` | Licence texts and OpenCV notice |

The library has no external dependencies. Image readers and video engines can use its plane operations.
