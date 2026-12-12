# Pixels module map

| Path | Responsibility |
| --- | --- |
| `pixels/__init__.tg` | Public import `pixels`, RGB matrices and grayscale 3×3 filtering |
| `pixels/_area.tg` | Exact Gray8 box-area downscaling |
| `pixels/_rgba.tg` | Interleaved RGBA8 byte-buffer kernels |
| `tests/area_test.tg` | Area-resize arithmetic, overlap, stride and destination reuse |
| `tests/pixels_test.tg` | Public API checks for arithmetic, edge padding and bad dimensions |
| `tests/rgba_test.tg` | Byte-buffer channel and stride checks |

The library has no external dependencies. Image readers and video engines can use its plane operations.
