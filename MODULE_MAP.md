# Pixels module map

| Path | Responsibility |
| --- | --- |
| `pixels/__init__.tg` | Public import `pixels`, RGB matrices and grayscale 3×3 filtering |
| `pixels/_area.tg` | Exact Gray8 box-area downscaling |
| `pixels/_rgba.tg` | Interleaved RGBA8 crop, buffer reuse and channel swap |
| `tests/area_test.tg` | Area-resize arithmetic, overlap, stride and destination reuse |
| `tests/pixels_test.tg` | 96 generated color-matrix cases, grayscale arithmetic and invalid geometry |
| `tests/rgba_test.tg` | Byte-buffer channel and stride checks |
| `tests/crop_test.tg` | 6,272 tight and padded RGBA8 crops. All bytes, destination reuse, aliasing and invalid bounds |

The library has no external dependencies. Image readers and video engines can use its plane operations.
