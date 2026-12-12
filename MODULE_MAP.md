# Pixels module map

| Path | Responsibility |
| --- | --- |
| `pixels/__init__.tg` | Public import `pixels`, RGB matrices and grayscale 3×3 filtering |
| `pixels/_area.tg` | Exact Gray8 box-area downscaling |
| pixels/_area_color.tg | Interleaved 8-bit and 16-bit box-area resizing with alpha weighting |
| pixels/_interleaved.tg | Interleaved crop, shape validation and byte-preserving row copies |
| pixels/_rgba.tg | Interleaved RGBA8 crop, source-over, buffer reuse and channel swap |
| 	ests/check_transforms.py, 	ests/transform_driver.tg | Exact color area, crop, stride and in-place checks |
| 	ests/area_test.tg | Area-resize arithmetic, overlap, stride and destination reuse |
| `tests/pixels_test.tg` | 96 generated color-matrix cases, grayscale arithmetic and invalid geometry |
| `tests/rgba_test.tg` | Byte-buffer channel and stride checks |
| `tests/crop_test.tg` | 6,272 tight and padded RGBA8 crops. All bytes, destination reuse, aliasing and invalid bounds |
| `tests/composite_test.tg` | All 65,536 alpha pairs, padding, aliasing and input validation |

The library has no external dependencies. Image readers and video engines can use its plane operations.
