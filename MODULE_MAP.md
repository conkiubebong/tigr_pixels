# Pixels module map

| Path | Responsibility |
| --- | --- |
| `pixels/__init__.tg` | Public import `pixels` and native pixel kernels |
| `tests/pixels_test.tg` | Public API checks for arithmetic, edge padding and bad dimensions |

The library has no external dependencies. Image readers and video engines can use its plane operations.
