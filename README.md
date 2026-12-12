# Tigr Pixels

Tigr Pixels provides native image-plane operations for Tigr programs. It starts with an RGB color matrix and a general 3x3 grayscale filter.

## Use and test

Use DaoMai 0.2.4 or newer. Place the `pixels/` directory in the consumer's `modules/` directory or add the checkout to the DaoMai import path.

```python
from pixels import rgba8_matrix

identity: list[int] = [256, 0, 0, 0, 0, 256, 0, 0, 0, 0, 256, 0]
result: list[int] = rgba8_matrix([0xff4080c0], 1, 1, 1, identity)
print(result[0])
```

```sh
daomai run --path . tests/pixels_test.tg
```

- `rgba8_matrix(data, width, height, stride, matrix)` reads straight-alpha RGBA8 packed as 0xAABBGGRR. It applies a row-major 3×4 affine transform to RGB with coefficient scale 256 and preserves alpha.
- `gray8_filter3(data, width, height, stride, weights, divisor, bias)` applies a row-major 3×3 correlation to Gray8 with replicated edges. It divides the sum, adds the bias and clips to the byte range.

The stride is measured in pixels. Supply at least stride × height samples. Both functions skip padding, return a new tightly packed list, and leave the input unchanged. Invalid geometry or coefficients raise `ValueError`. The kernels use scalar integer arithmetic. Large color transforms whose rows each select at most one RGB input use three 256-entry lookup tables.

Use the code under MIT or Apache-2.0, at your option. See [LICENSE-MIT](LICENSE-MIT) and [LICENSE-APACHE](LICENSE-APACHE).
